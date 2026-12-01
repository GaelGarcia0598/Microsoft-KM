"""Microsoft IT Support Knowledge Management - final integrated prototype."""

from __future__ import annotations

import sys
from pathlib import Path

import networkx as nx
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from classifier import classify_text, make_model, train_and_evaluate  # noqa: E402
from common import load_documents  # noqa: E402
from language import build_chat_response, category_label, t  # noqa: E402
from semantic_search import SemanticSearch  # noqa: E402


st.set_page_config(
    page_title="Microsoft Knowledge Desk",
    page_icon="M",
    layout="wide",
)


@st.cache_resource
def build_system():
    """Build and retain the shared repository, search index, and classifier."""
    docs = load_documents()
    search = SemanticSearch(docs)

    X = [d["text"] for d in docs]
    y = [d["category"] for d in docs]
    model = make_model("logistic_regression").fit(X, y)
    return docs, search, model


docs, search_engine, classifier_model = build_system()


def source_card(doc, score=None, language="en"):
    """Render one grounded result using Streamlit-native components."""
    label = f"{doc['id']} | {doc['title']}"
    if score is not None:
        label += f"  -  {t('similarity', language)} {score:.3f}"
    with st.expander(label, expanded=True):
        st.caption(
            f"{category_label(doc['category'], language)} · "
            f"{t('source_language_label', language)}"
        )
        st.write(doc["text"])


def build_knowledge_graph(language="en"):
    """Build an expanded document-concept-category graph."""
    graph = nx.Graph()

    category_icons = {
        "policy": "blue",
        "manual": "orange",
        "incident_report": "red",
        "kb_article": "green",
        "technical_doc": "purple",
        "project_report": "gold",
    }
    system_nodes = [
        ("Azure VPN Gateway", "System"),
        ("Microsoft 365", "System"),
        ("Microsoft Defender", "System"),
        ("Microsoft Entra ID", "System"),
        ("Printer / Windows", "System"),
        ("Database / Dynamics 365", "System"),
    ]
    topic_nodes = [
        ("VPN", "Topic"),
        ("Password / Authentication", "Topic"),
        ("Email", "Topic"),
        ("Security", "Topic"),
        ("Printer", "Topic"),
        ("Backup", "Topic"),
        ("Performance", "Topic"),
    ]
    for name, kind in system_nodes + topic_nodes:
        graph.add_node(name, kind=kind)

    graph.add_node("Support Technician", kind="Technician")
    graph.add_node("IT Support Department", kind="Department")
    graph.add_edge("Support Technician", "IT Support Department", relation="memberOf")

    systems_by_category = {
        "policy": ["Microsoft 365", "Microsoft Entra ID", "Database / Dynamics 365"],
        "manual": ["Azure VPN Gateway", "Printer / Windows", "Microsoft 365"],
        "incident_report": ["Azure VPN Gateway", "Microsoft 365", "Microsoft Defender", "Database / Dynamics 365"],
        "kb_article": ["Azure VPN Gateway", "Microsoft 365", "Printer / Windows", "Microsoft Defender"],
        "technical_doc": ["Azure VPN Gateway", "Microsoft 365", "Database / Dynamics 365"],
        "project_report": ["Microsoft 365", "Azure VPN Gateway", "Microsoft Defender"],
    }
    topics_by_category = {
        "policy": ["Password / Authentication", "Security", "Backup"],
        "manual": ["VPN", "Email", "Printer", "Password / Authentication"],
        "incident_report": ["VPN", "Security", "Performance", "Backup"],
        "kb_article": ["VPN", "Email", "Printer", "Security", "Password / Authentication", "Performance"],
        "technical_doc": ["VPN", "Email", "Security", "Backup"],
        "project_report": ["Performance", "Security", "Backup"],
    }
    for category in category_icons:
        category_name = category_label(category, language)
        graph.add_node(category_name, kind="Category")
        graph.add_edge(category_name, "IT Support Department", relation="ownedBy")

    topic_term_map = {
        "vpn": ["VPN", "Azure VPN Gateway"],
        "password": ["Password / Authentication", "Microsoft Entra ID"],
        "email": ["Email", "Microsoft 365"],
        "security": ["Security", "Microsoft Defender"],
        "printer": ["Printer", "Printer / Windows"],
        "backup": ["Backup", "Database / Dynamics 365"],
        "database": ["Database / Dynamics 365", "Performance"],
        "slow": ["Performance", "Printer / Windows"],
        "ransomware": ["Security", "Microsoft Defender"],
        "network": ["VPN", "Azure VPN Gateway"],
    }

    for doc in docs:
        title = doc["title"]
        graph.add_node(doc["id"], kind="Document", title=title, category=doc["category"])
        graph.add_edge(
            doc["id"],
            category_label(doc["category"], language),
            relation="belongsTo",
        )
        text = doc["text"].lower()
        for term, names in topic_term_map.items():
            if term in text:
                for name in names:
                    graph.add_edge(doc["id"], name, relation="about")
        for name in systems_by_category.get(doc["category"], []):
            graph.add_edge(doc["id"], name, relation="describes")
        for name in topics_by_category.get(doc["category"], []):
            graph.add_edge(doc["id"], name, relation="aboutTopic")
    return graph


@st.cache_data
def plot_knowledge_graph(language="en"):
    graph = build_knowledge_graph(language)
    pos = nx.spring_layout(graph, seed=42, k=0.22)
    color_map = {
        "Document": "#59A14F",
        "Category": "#EDC948",
        "Topic": "#4E79A7",
        "System": "#F28E2B",
        "Technician": "#B07AA1",
        "Department": "#E15759",
    }

    edge_x, edge_y = [], []
    for source, target in graph.edges():
        x0, y0 = pos[source]
        x1, y1 = pos[target]
        edge_x += [x0, x1, None]
        edge_y += [y0, y1, None]
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        mode="lines",
        line=dict(width=0.5, color="#9CA3AF"),
        hoverinfo="none",
    )
    traces = [edge_trace]
    for kind, color in color_map.items():
        nodes = [node for node, data in graph.nodes(data=True) if data["kind"] == kind]
        node_x = [pos[node][0] for node in nodes]
        node_y = [pos[node][1] for node in nodes]
        hover = []
        for node in nodes:
            data = graph.nodes[node]
            hover.append(data.get("title") or node)
        traces.append(go.Scatter(
            x=node_x, y=node_y,
            mode="markers+text",
            text=[node if kind != "Document" else "" for node in nodes],
            textposition="top center",
            textfont=dict(size=8),
            hovertext=hover,
            hoverinfo="text",
            marker=dict(size=13 if kind != "Document" else 7, color=color, line=dict(width=1, color="#fff")),
            name=t(f"graph_kind_{kind.lower()}", language),
        ))
    figure = go.Figure(
        data=traces,
        layout=go.Layout(
            title=t("graph_title", language),
            showlegend=True,
            hovermode="closest",
            margin=dict(b=10, l=10, r=10, t=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            height=650,
        ),
    )
    return figure


if "query_history" not in st.session_state:
    st.session_state.query_history = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


language_option = st.sidebar.selectbox(
    f"{t('language_label', 'en')} / {t('language_label', 'es')}",
    [t("english", "en"), t("spanish", "es")],
    key="interface_language",
)
language = "es" if language_option == t("spanish", "es") else "en"

st.sidebar.title(t("brand", language))
st.sidebar.caption(t("synthetic_caption", language))
st.sidebar.metric(t("documents_metric", language), len(docs))
st.sidebar.metric(t("categories_metric", language), 6)
page = st.sidebar.radio(
    t("workspace_label", language),
    [
        t("overview_nav", language),
        t("search_nav", language),
        t("chat_nav", language),
        t("graph_nav", language),
        t("evaluation_nav", language),
    ],
)


if page == t("overview_nav", language):
    st.title(t("overview_title", language))
    st.caption(t("overview_caption", language))
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(t("documents_metric", language), len(docs))
    col2.metric(t("categories_metric", language), 6)
    col3.metric(t("classifier_cv_metric", language), "93.8%")
    col4.metric(t("search_top1_metric", language), "92%")

    st.info(t("synthetic_notice", language))

    st.subheader(t("integrated_flow", language))
    st.graphviz_chart(
        f"""
        digraph G {{
          rankdir=LR;
          node [shape=box, style="rounded,filled", fillcolor="#EAF2F8", fontname="Arial"];
          repo [label="{t('repository_node', language)}"];
          classify [label="{t('classifier_node', language)}"];
          retrieve [label="{t('cosine_retrieval_node', language)}"];
          recommend [label="{t('recommended_documents', language)}"];
          chatbot [label="{t('chat_nav', language)}"];
          graph [label="{t('graph_nav', language)}"];
          ui [label="{t('streamlit_node', language)}"];
          repo -> classify -> ui;
          repo -> retrieve -> recommend -> ui;
          retrieve -> chatbot -> ui;
          repo -> graph -> ui;
        }}
        """
    )
    st.markdown(
        f"**{t('prototype_scope', language)}**\n\n"
        f"- {t('scope_classification', language)}\n"
        f"- {t('scope_search', language)}\n"
        f"- {t('scope_chat', language)}\n"
        f"- {t('scope_graph', language)}"
    )


elif page == t("search_nav", language):
    st.title(t("search_title", language))
    st.caption(t("english_corpus_note", language))
    query = st.text_input(
        t("search_query_label", language),
        placeholder=t("search_placeholder", language),
    )
    expand = st.toggle(t("ontology_toggle", language), value=True)
    top_k = st.slider(t("recommendations_count", language), 1, 10, 5)

    if st.button(t("search_button", language), type="primary"):
        if not query.strip():
            st.warning(t("search_empty", language))
        else:
            with st.spinner(t("search_spinner", language)):
                hits = search_engine.search(query, k=top_k, expand=expand)
                st.session_state.query_history.append(query)
            if not hits:
                st.info(t("search_no_matches", language))
            else:
                st.subheader(t("ranked_results", language))
                for rank, (doc, score) in enumerate(hits, start=1):
                    st.markdown(f"**{rank}.**")
                    source_card(doc, score, language)

                st.subheader(t("recommended_documents", language))
                context_queries = " ".join(st.session_state.query_history[-5:])
                context_hits = search_engine.search(context_queries, k=min(top_k, 5), expand=False)
                for doc, score in context_hits:
                    if doc["id"] not in {h["id"] for h, _ in hits}:
                        source_card(doc, score, language)

                ranked_categories = sorted(
                    {doc["category"] for doc, _ in hits}
                )
                st.caption(
                    f"{t('context_signal', language)}: "
                    + (", ".join(st.session_state.query_history[-5:]))
                    + f" | {t('result_categories', language)}: "
                    + ", ".join(category_label(category, language) for category in ranked_categories)
                )


elif page == t("chat_nav", language):
    st.title(t("chat_title", language))
    st.caption(
        f"{t('chat_caption', language)}. {t('english_corpus_note', language)}"
    )

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
            if message.get("sources"):
                st.caption(f"{t('sources_label', language)}: " + ", ".join(message["sources"]))
            for excerpt in message.get("evidence", []):
                st.caption(t("evidence_label", language))
                st.write(f"{excerpt['id']} | {excerpt['title']}")
                st.code(excerpt["excerpt"])

    prompt = st.chat_input(t("chat_prompt", language))
    if prompt:
        if not prompt.strip():
            st.warning(t("chat_empty", language))
        else:
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)

            hits = search_engine.search(prompt, k=3, expand=True)
            answer, evidence = build_chat_response(hits, language)
            sources = [item["id"] for item in evidence]

            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                    "evidence": evidence,
                }
            )
            st.session_state.query_history.append(prompt)
            with st.chat_message("assistant"):
                st.write(answer)
                if sources:
                    st.caption(f"{t('sources_label', language)}: " + ", ".join(sources))
                    for excerpt in evidence:
                        st.caption(t("evidence_label", language))
                        st.write(f"{excerpt['id']} | {excerpt['title']}")
                        st.code(excerpt["excerpt"])


elif page == t("graph_nav", language):
    st.title(t("graph_title", language))
    st.caption(t("graph_caption", language))
    focus = st.selectbox(
        t("focus_category", language),
        [None, "policy", "manual", "incident_report", "kb_article", "technical_doc", "project_report"],
        format_func=lambda value: (
            t("all_categories", language)
            if value is None
            else category_label(value, language)
        ),
    )
    figure = plot_knowledge_graph(language)
    if focus is not None:
        matching = [
            doc["id"] for doc in docs
            if doc["category"] == focus
        ]
        st.caption(
            f"{category_label(focus, language)}: {len(matching)} "
            f"{t('graph_category_documents', language)}"
        )
    st.plotly_chart(figure, use_container_width=True)

    st.subheader(t("ontology_relationships", language))
    st.dataframe(
        [
            {t("relation", language): t("relation_derived_from", language), t("from", language): "KB-201", t("to", language): "IR-INC-1001"},
            {t("relation", language): t("relation_solves", language), t("from", language): "KB-201", t("to", language): "INC-1001"},
            {t("relation", language): t("relation_describes", language), t("from", language): "KB-201", t("to", language): "Azure VPN Gateway"},
            {t("relation", language): t("relation_governs", language), t("from", language): "Remote Work Policy", t("to", language): "Azure VPN Gateway"},
            {t("relation", language): t("relation_about_topic", language), t("from", language): "Incident Report / KB Article", t("to", language): "VPN / Security"},
            {t("relation", language): t("relation_owned_by", language), t("from", language): "Document", t("to", language): "Support / Operations Department"},
        ],
        use_container_width=True,
    )


else:
    st.title(t("evaluation_title", language))

    st.subheader(t("classification_section", language))
    col1, col2 = st.columns(2)
    with col1:
        st.metric(t("test_accuracy", language), "91.7%")
        st.metric(t("macro_recall", language), "91.7%")
    with col2:
        st.metric(t("logistic_cv", language), "93.8%")
        st.metric(t("naive_bayes_cv", language), "87.6%")
    st.image(
        str(ROOT / "evidence" / "confusion_matrix.png"),
        caption=t("confusion_matrix", language),
    )

    st.subheader(t("retrieval_section", language))
    st.metric(t("semantic_top1", language), "92%", t("test_queries", language))
    st.table([
        {
            t("test_case", language): "1",
            t("query", language): t("vpn_test_case", language),
            t("top_document", language): t("vpn_top_document", language),
            t("relevant", language): t("use_case_dependent", language),
            t("observed_value", language): t("retrieval_evidence", language),
        },
        {
            t("test_case", language): "2",
            t("query", language): t("printer_test_case", language),
            t("top_document", language): t("printer_top_document", language),
            t("relevant", language): t("yes", language),
            t("observed_value", language): t("category_match", language),
        },
        {
            t("test_case", language): "3",
            t("query", language): t("ransomware_test_case", language),
            t("top_document", language): t("ransomware_top_document", language),
            t("relevant", language): t("yes", language),
            t("observed_value", language): t("category_match", language),
        },
        {
            t("test_case", language): "4",
            t("query", language): t("password_test_case", language),
            t("top_document", language): t("password_top_document", language),
            t("relevant", language): t("yes", language),
            t("observed_value", language): t("category_match", language),
        },
        {
            t("test_case", language): "5",
            t("query", language): t("database_test_case", language),
            t("top_document", language): t("database_top_document", language),
            t("relevant", language): t("yes", language),
            t("observed_value", language): t("category_match", language),
        },
    ])

    st.subheader(t("usability_review", language))
    st.table(
        [
            {
                t("criterion", language): t("ease_of_use", language),
                t("observed_result", language): t("ease_result", language),
                t("interpretation", language): t("low_learning", language),
            },
            {
                t("criterion", language): t("clarity", language),
                t("observed_result", language): t("clarity_result", language),
                t("interpretation", language): t("interpretable", language),
            },
            {
                t("criterion", language): t("navigation", language),
                t("observed_result", language): t("navigation_result", language),
                t("interpretation", language): t("exploration", language),
            },
            {
                t("criterion", language): t("grounding", language),
                t("observed_result", language): t("grounding_result", language),
                t("interpretation", language): t("unsupported_claims", language),
            },
        ]
    )
    st.subheader(t("executive_conclusion", language))
    st.write(t("executive_summary", language))
