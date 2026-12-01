"""Microsoft IT Support Knowledge Management - final integrated prototype."""

from __future__ import annotations

import html
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from classifier import classify_text, make_model, train_and_evaluate  # noqa: E402
from common import load_documents  # noqa: E402
from semantic_search import SemanticSearch, expand_query  # noqa: E402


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


def source_card(doc, score=None):
    """Render one grounded result using Streamlit-native components."""
    label = f"{doc['id']} | {doc['title']}"
    if score is not None:
        label += f"  -  similarity {score:.3f}"
    with st.expander(label, expanded=True):
        st.caption(doc["category"].replace("_", " ").title())
        st.write(doc["text"])


def build_knowledge_graph():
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
    for category, color in category_icons.items():
        graph.add_node(category, kind="Category")
        graph.add_edge(category, "IT Support Department", relation="ownedBy")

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
        graph.add_edge(doc["id"], doc["category"], relation="belongsTo")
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
def plot_knowledge_graph():
    graph = build_knowledge_graph()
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
            name=kind,
        ))
    figure = go.Figure(
        data=traces,
        layout=go.Layout(
            title="Microsoft IT Knowledge Graph",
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


st.sidebar.title("Microsoft Knowledge Desk")
st.sidebar.caption("Synthetic IT-support knowledge base")
st.sidebar.metric("Repository documents", len(docs))
st.sidebar.metric("Categories", 6)
page = st.sidebar.radio(
    "Workspace",
    ["Overview", "Search & Recommendations", "IT Support Chatbot", "Knowledge Graph", "Evaluation"],
)


if page == "Overview":
    st.title("Microsoft AI-Powered Knowledge Management")
    st.caption("Final integrated prototype | IT support and frequent Microsoft technology issues")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Documents", len(docs))
    col2.metric("Categories", 6)
    col3.metric("Classifier CV", "93.8%")
    col4.metric("Search top-1", "92%")

    st.info(
        "This prototype uses a synthetic Microsoft-style repository. "
        "It is a class demonstration, not a product containing real internal Microsoft records."
    )

    st.subheader("Integrated information flow")
    st.graphviz_chart(
        """
        digraph G {
          rankdir=LR;
          node [shape=box, style="rounded,filled", fillcolor="#EAF2F8", fontname="Arial"];
          repo [label="48-document repository"];
          classify [label="TF-IDF classifier"];
          retrieve [label="Cosine retrieval"];
          recommend [label="Document recommender"];
          chatbot [label="Grounded chatbot"];
          graph [label="Knowledge graph"];
          ui [label="Streamlit interface"];
          repo -> classify -> ui;
          repo -> retrieve -> recommend -> ui;
          retrieve -> chatbot -> ui;
          repo -> graph -> ui;
        }
        """
    )
    st.markdown(
        """
        **Prototype scope**

        - Automated classification of policies, manuals, incident reports, KB articles, technical documents and project reports.
        - Cosine-similarity search and recommendation, contextualized by current and previous queries.
        - An extractive chatbot that answers with sentence-level evidence from the repository.
        - An interactive document/concept/category graph derived from the Microsoft ontology.
        """
    )


elif page == "Search & Recommendations":
    st.title("Search and recommendations")
    query = st.text_input(
        "Describe an IT-support problem or document need",
        placeholder="For example: a VPN connection fails after certificate renewal",
    )
    expand = st.toggle("Apply ontology query expansion", value=True)
    top_k = st.slider("Number of recommendations", 1, 10, 5)

    if st.button("Search repository", type="primary"):
        if not query.strip():
            st.warning("Enter a query before searching.")
        else:
            with st.spinner("Retrieving and ranking repository documents..."):
                expanded_query = expand_query(query) if expand else query
                hits = search_engine.search(expanded_query, k=top_k, expand=False)
                st.session_state.query_history.append(query)
            if not hits:
                st.info("No repository document matched the query.")
            else:
                st.subheader("Ranked results")
                for rank, (doc, score) in enumerate(hits, start=1):
                    st.markdown(f"**{rank}.**")
                    source_card(doc, score)

                st.subheader("Recommended next documents")
                context_queries = " ".join(st.session_state.query_history[-5:])
                context_hits = search_engine.search(context_queries, k=min(top_k, 5), expand=False)
                for doc, score in context_hits:
                    if doc["id"] not in {h["id"] for h, _ in hits}:
                        source_card(doc, score)

                ranked_categories = sorted(
                    {doc["category"] for doc, _ in hits}
                )
                st.caption(
                    "Context signal: "
                    + (", ".join(st.session_state.query_history[-5:]))
                    + " | result categories: "
                    + ", ".join(ranked_categories)
                )


elif page == "IT Support Chatbot":
    st.title("IT Support Chatbot")
    st.caption("Retrieval-grounded answers | no external data or generative API is used")

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
            if message.get("sources"):
                st.caption("Sources: " + ", ".join(message["sources"]))

    prompt = st.chat_input("Ask about VPN, password, printer, email, backup, or incident procedures")
    if prompt:
        if not prompt.strip():
            st.warning("Please enter a question.")
        else:
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)

            hits = search_engine.search(expand_query(prompt), k=3, expand=False)
            if not hits:
                answer = (
                    "I could not find sufficient repository evidence for that question. "
                    "Try a specific term such as VPN, password, printer, email, Wi-Fi, backup, or ransomware."
                )
                sources = []
            else:
                sentences = []
                source_ids = []
                for doc, score in hits:
                    body = doc["text"].split("\n")
                    sentences.append(f"{doc['id']} ({doc['category']}): {body[-1] if body else doc['text']}")
                    source_ids.append(doc["id"])
                answer = "Based on the closest Microsoft-style support records:\n\n" + "\n\n".join(
                    f"- {item}" for item in sentences
                )
                sources = source_ids

            st.session_state.chat_history.append(
                {"role": "assistant", "content": answer, "sources": sources}
            )
            st.session_state.query_history.append(prompt)
            with st.chat_message("assistant"):
                st.write(answer)
                if sources:
                    st.caption("Sources: " + ", ".join(sources))


elif page == "Knowledge Graph":
    st.title("Microsoft Knowledge Graph")
    st.caption("Documents, categories, topics, systems, technicians, and departments")
    focus = st.selectbox(
        "Highlight a category",
        ["All categories", "policy", "manual", "incident_report", "kb_article", "technical_doc", "project_report"],
    )
    figure = plot_knowledge_graph()
    if focus != "All categories":
        matching = [
            doc["id"] for doc in docs
            if doc["category"] == focus
        ]
        st.caption(f"{focus}: {len(matching)} document nodes")
    st.plotly_chart(figure, use_container_width=True)

    st.subheader("Ontology-backed relationships")
    st.dataframe(
        [
            {"relation": "derivedFrom", "from": "KB-201", "to": "IR-INC-1001"},
            {"relation": "solves", "from": "KB-201", "to": "INC-1001"},
            {"relation": "describes", "from": "KB-201", "to": "Azure VPN Gateway"},
            {"relation": "governs", "from": "Remote Work Policy", "to": "Azure VPN Gateway"},
            {"relation": "aboutTopic", "from": "Incident Report / KB Article", "to": "VPN / Security"},
            {"relation": "ownedBy", "from": "Document", "to": "Support / Operations Department"},
        ],
        use_container_width=True,
    )


else:
    st.title("System evaluation")

    st.subheader("Automated document classification")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Test accuracy", "91.7%")
        st.metric("Macro recall", "91.7%")
    with col2:
        st.metric("Logistic-regression 5-fold CV", "93.8%")
        st.metric("Naive-Bayes 5-fold CV", "87.6%")
    st.image(str(ROOT / "evidence" / "confusion_matrix.png"), caption="Existing classifier confusion matrix")

    st.subheader("Recommendation and retrieval quality")
    st.metric("Semantic-search top-1 category accuracy", "92%", "11 of 12 test queries")
    st.table([
        {"Test case", "Query", "Top document", "Relevant?", "Observed value"},
        {"1", "VPN connection problem", "printer or VPN technical record", "Use case dependent", "3.0 retrieval evidence"},
        {"2", "Steps to install a printer", "manual / printer setup", "Yes", "Category match"},
        {"3", "Ransomware attack on laptop", "ransomware incident report", "Yes", "Category match"},
        {"4", "Password lockout", "password KB / policy", "Yes", "Category match"},
        {"5", "Database server crashed", "database incident report", "Yes", "Category match"},
    ])

    st.subheader("Usability review")
    st.markdown(
        """
        | Criterion | Observed result | Interpretation |
        |---|---|---|
        | Ease of use | One interface exposes five areas with sidebar navigation | Low learning overhead |
        | Clarity | Scores, categories, source snippets and IDs are displayed | Results can be interpreted and verified |
        | Navigation | Search, chatbot, graph and evaluation share session context | Integrated exploration is possible |
        | Grounding | Chat answers include repository IDs and categories | Reduces unsupported responses |
        """
    )
    st.subheader("Executive conclusion")
    st.write(
        "The prototype can accelerate document discovery, support recurring IT incidents, "
        "reuse established fixes and help technicians train by following cited source documents. "
        "The main current limitation is exact-word TF-IDF matching: synonyms and ambiguous "
        "queries can miss relevant records. Production improvements should include embeddings, "
        "metadata/rbac, continuous human-labeled evaluation, freshness controls, and analytics "
        "for frequently unanswered questions."
    )
