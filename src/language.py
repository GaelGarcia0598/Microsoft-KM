"""English and Spanish interface text and chatbot response helpers."""

TEXT = {
    "language_label": {"en": "Language", "es": "Idioma"},
    "english": {"en": "English", "es": "English"},
    "spanish": {"en": "Spanish", "es": "Español"},
    "brand": {"en": "Microsoft Knowledge Desk", "es": "Centro de Conocimiento Microsoft"},
    "synthetic_caption": {"en": "Synthetic IT-support knowledge base", "es": "Base de conocimiento sintética de soporte de TI"},
    "documents_metric": {"en": "Repository documents", "es": "Documentos del repositorio"},
    "categories_metric": {"en": "Categories", "es": "Categorías"},
    "workspace_label": {"en": "Workspace", "es": "Área de trabajo"},
    "overview_nav": {"en": "Overview", "es": "Resumen"},
    "search_nav": {"en": "Search & Recommendations", "es": "Búsqueda y recomendaciones"},
    "chat_nav": {"en": "IT Support Chatbot", "es": "Chatbot de soporte de TI"},
    "graph_nav": {"en": "Knowledge Graph", "es": "Grafo de conocimiento"},
    "evaluation_nav": {"en": "Evaluation", "es": "Evaluación"},
    "classification_nav": {"en": "Classify text", "es": "Clasificar texto"},
    "classification_title": {"en": "Classify new text", "es": "Clasificar texto nuevo"},
    "classification_caption": {
        "en": "Enter text to see its predicted document category and the model's probability ranking.",
        "es": "Escribe un texto para ver la categoría documental predicha y el orden de probabilidades del modelo.",
    },
    "classification_language_note": {
        "en": "The classifier is trained on English repository documents; English input is recommended.",
        "es": "El clasificador se entrenó con documentos del repositorio en inglés; se recomienda ingresar texto en inglés.",
    },
    "classification_input": {"en": "Text to classify", "es": "Texto que se clasificará"},
    "classification_placeholder": {
        "en": "Paste or type a support document, policy, incident, or other text...",
        "es": "Pega o escribe un documento de soporte, política, incidente u otro texto...",
    },
    "classification_button": {"en": "Classify text", "es": "Clasificar texto"},
    "classification_empty": {"en": "Enter text before classifying.", "es": "Escribe un texto antes de clasificarlo."},
    "predicted_category": {"en": "Predicted category", "es": "Categoría predicha"},
    "confidence": {"en": "Top-category probability", "es": "Probabilidad de la categoría principal"},
    "probability_ranking": {"en": "Category probability ranking", "es": "Orden de probabilidad por categoría"},
    "category": {"en": "Category", "es": "Categoría"},
    "probability": {"en": "Probability", "es": "Probabilidad"},
    "evaluation_scope_note": {
        "en": "One expected relevant document is labeled per query; other retrieved documents are unjudged, and missing top-5 slots count as nonrelevant.",
        "es": "Se etiqueta un documento relevante esperado por consulta; los demás documentos recuperados no tienen etiqueta y los espacios vacíos del top 5 cuentan como no relevantes.",
    },
    "precision_at_5": {"en": "Precision@5", "es": "Precisión@5"},
    "recall_at_5": {"en": "Recall@5", "es": "Exhaustividad@5"},
    "hit_rate_at_5": {"en": "HitRate@5", "es": "Tasa de aciertos@5"},
    "expected_document": {"en": "Expected relevant document", "es": "Documento relevante esperado"},
    "retrieved_documents": {"en": "Retrieved documents (top 5)", "es": "Documentos recuperados (top 5)"},
    "overview_title": {"en": "Microsoft AI-Powered Knowledge Management", "es": "Gestión del conocimiento con IA de Microsoft"},
    "overview_caption": {"en": "Final integrated prototype | IT support and frequent Microsoft technology issues", "es": "Prototipo integrado final | Soporte de TI y problemas frecuentes de tecnologías Microsoft"},
    "repository_node": {"en": "48-document repository", "es": "Repositorio de 48 documentos"},
    "classifier_node": {"en": "TF-IDF classifier", "es": "Clasificador TF-IDF"},
    "cosine_retrieval_node": {"en": "Cosine retrieval", "es": "Recuperación por similitud coseno"},
    "streamlit_node": {"en": "Streamlit interface", "es": "Interfaz de Streamlit"},
    "classifier_cv_metric": {"en": "Classifier CV", "es": "Validación cruzada del clasificador"},
    "search_top1_metric": {"en": "Search top-1", "es": "Búsqueda: top 1"},
    "synthetic_notice": {
        "en": "This prototype uses a synthetic Microsoft-style repository. It is a class demonstration, not a product containing real internal Microsoft records.",
        "es": "Este prototipo usa un repositorio sintético inspirado en Microsoft. Es una demostración académica, no un producto con registros internos reales de Microsoft.",
    },
    "integrated_flow": {"en": "Integrated information flow", "es": "Flujo de información integrado"},
    "prototype_scope": {"en": "Prototype scope", "es": "Alcance del prototipo"},
    "scope_classification": {
        "en": "Automated classification of policies, manuals, incident reports, KB articles, technical documents and project reports.",
        "es": "Clasificación automática de políticas, manuales, informes de incidentes, artículos de conocimiento, documentos técnicos e informes de proyectos.",
    },
    "scope_search": {
        "en": "Cosine-similarity search and recommendation, contextualized by current and previous queries.",
        "es": "Búsqueda y recomendaciones por similitud coseno, contextualizadas con la consulta actual y las anteriores.",
    },
    "scope_chat": {
        "en": "An extractive chatbot that answers with sentence-level evidence from the repository.",
        "es": "Un chatbot extractivo que responde con evidencia a nivel de oración del repositorio.",
    },
    "scope_graph": {
        "en": "An interactive document/concept/category graph derived from the Microsoft ontology.",
        "es": "Un grafo interactivo de documentos, conceptos y categorías basado en la ontología de Microsoft.",
    },
    "search_title": {"en": "Search and recommendations", "es": "Búsqueda y recomendaciones"},
    "search_query_label": {"en": "Describe an IT-support problem or document need", "es": "Describe un problema de soporte de TI o qué documento necesitas"},
    "search_placeholder": {
        "en": "For example: a VPN connection fails after certificate renewal",
        "es": "Por ejemplo: la conexión VPN falla después de renovar el certificado",
    },
    "ontology_toggle": {"en": "Apply ontology query expansion", "es": "Ampliar la consulta con la ontología"},
    "recommendations_count": {"en": "Number of recommendations", "es": "Número de recomendaciones"},
    "search_button": {"en": "Search repository", "es": "Buscar en el repositorio"},
    "search_empty": {"en": "Enter a query before searching.", "es": "Escribe una consulta antes de buscar."},
    "search_spinner": {"en": "Retrieving and ranking repository documents...", "es": "Buscando y clasificando documentos del repositorio..."},
    "search_no_matches": {"en": "No repository document matched the query.", "es": "Ningún documento del repositorio coincide con la consulta."},
    "ranked_results": {"en": "Ranked results", "es": "Resultados clasificados"},
    "recommended_documents": {"en": "Recommended next documents", "es": "Siguientes documentos recomendados"},
    "context_signal": {"en": "Context signal", "es": "Contexto de búsqueda"},
    "result_categories": {"en": "result categories", "es": "categorías de resultados"},
    "similarity": {"en": "similarity", "es": "similitud"},
    "english_corpus_note": {
        "en": "Search works in English and Spanish; source documents and excerpts remain in English.",
        "es": "La búsqueda funciona en inglés y español; los documentos fuente y sus extractos se conservan en inglés.",
    },
    "source_language_label": {"en": "Original English source", "es": "Fuente original en inglés"},
    "chat_title": {"en": "IT Support Chatbot", "es": "Chatbot de soporte de TI"},
    "chat_caption": {
        "en": "Retrieval-grounded answers | no external data or generative API is used",
        "es": "Respuestas basadas en recuperación | no se usan datos externos ni API generativa",
    },
    "chat_prompt": {
        "en": "Ask about VPN, password, printer, email, backup, or incident procedures",
        "es": "Pregunta sobre VPN, contraseñas, impresoras, correo, copias de seguridad o procedimientos de incidentes",
    },
    "chat_empty": {"en": "Please enter a question.", "es": "Escribe una pregunta."},
    "chat_no_evidence": {
        "en": "I couldn't find enough evidence in the English knowledge base to answer. Try a specific term such as VPN, password, printer, email, Wi-Fi, backup, or ransomware.",
        "es": "No encontré suficiente evidencia en la base de conocimiento en inglés para responder. Prueba con un término específico como VPN, contraseña, impresora, correo, Wi-Fi, copia de seguridad o ransomware.",
    },
    "chat_best_match": {"en": "The most relevant document is", "es": "El documento más relevante es"},
    "chat_evidence_notice": {
        "en": "The cited excerpts below are original English and are shown unchanged.",
        "es": "Los extractos citados a continuación están en inglés original y se muestran sin cambios.",
    },
    "sources_label": {"en": "Sources", "es": "Fuentes"},
    "evidence_label": {"en": "English source excerpt (unchanged)", "es": "Extracto de la fuente en inglés (sin cambios)"},
    "graph_title": {"en": "Microsoft Knowledge Graph", "es": "Grafo de conocimiento de Microsoft"},
    "graph_caption": {
        "en": "Documents, categories, topics, systems, technicians, and departments",
        "es": "Documentos, categorías, temas, sistemas, técnicos y departamentos",
    },
    "focus_category": {"en": "Highlight a category", "es": "Resaltar una categoría"},
    "all_categories": {"en": "All categories", "es": "Todas las categorías"},
    "graph_category_documents": {"en": "document nodes", "es": "nodos de documentos"},
    "ontology_relationships": {"en": "Ontology-backed relationships", "es": "Relaciones basadas en la ontología"},
    "relation": {"en": "Relation", "es": "Relación"},
    "from": {"en": "From", "es": "Desde"},
    "to": {"en": "To", "es": "Hasta"},
    "relation_derived_from": {"en": "derivedFrom", "es": "derivadaDe"},
    "relation_solves": {"en": "solves", "es": "resuelve"},
    "relation_describes": {"en": "describes", "es": "describe"},
    "relation_governs": {"en": "governs", "es": "rige"},
    "relation_about_topic": {"en": "aboutTopic", "es": "trataSobre"},
    "relation_owned_by": {"en": "ownedBy", "es": "perteneceA"},
    "evaluation_title": {"en": "System evaluation", "es": "Evaluación del sistema"},
    "classification_section": {"en": "Automated document classification", "es": "Clasificación automática de documentos"},
    "test_accuracy": {"en": "Test accuracy", "es": "Precisión de prueba"},
    "macro_recall": {"en": "Macro recall", "es": "Exhaustividad macro"},
    "logistic_cv": {"en": "Logistic-regression 5-fold CV", "es": "Validación cruzada (5 pliegues) de regresión logística"},
    "naive_bayes_cv": {"en": "Naive-Bayes 5-fold CV", "es": "Validación cruzada (5 pliegues) de Naive Bayes"},
    "confusion_matrix": {"en": "Existing classifier confusion matrix", "es": "Matriz de confusión del clasificador actual"},
    "retrieval_section": {"en": "Recommendation and retrieval quality", "es": "Calidad de recomendaciones y recuperación"},
    "semantic_top1": {"en": "Semantic-search top-1 category accuracy", "es": "Precisión de categoría top-1 de búsqueda semántica"},
    "test_queries": {"en": "11 of 12 test queries", "es": "11 de 12 consultas de prueba"},
    "test_case": {"en": "Test case", "es": "Caso de prueba"},
    "query": {"en": "Query", "es": "Consulta"},
    "top_document": {"en": "Top document", "es": "Documento principal"},
    "relevant": {"en": "Relevant?", "es": "¿Relevante?"},
    "observed_value": {"en": "Observed value", "es": "Valor observado"},
    "vpn_test_case": {"en": "VPN connection problem", "es": "Problema de conexión VPN"},
    "vpn_top_document": {"en": "printer or VPN technical record", "es": "registro técnico de impresora o VPN"},
    "use_case_dependent": {"en": "Use case dependent", "es": "Depende del caso de uso"},
    "retrieval_evidence": {"en": "3.0 retrieval evidence", "es": "3.0 de evidencia de recuperación"},
    "printer_test_case": {"en": "Steps to install a printer", "es": "Pasos para instalar una impresora"},
    "printer_top_document": {"en": "manual / printer setup", "es": "manual / configuración de impresora"},
    "yes": {"en": "Yes", "es": "Sí"},
    "category_match": {"en": "Category match", "es": "Coincidencia de categoría"},
    "ransomware_test_case": {"en": "Ransomware attack on laptop", "es": "Ataque de ransomware en portátil"},
    "ransomware_top_document": {"en": "ransomware incident report", "es": "informe de incidente de ransomware"},
    "password_test_case": {"en": "Password lockout", "es": "Bloqueo de contraseña"},
    "password_top_document": {"en": "password KB / policy", "es": "artículo de conocimiento / política de contraseñas"},
    "database_test_case": {"en": "Database server crashed", "es": "Falló el servidor de base de datos"},
    "database_top_document": {"en": "database incident report", "es": "informe de incidente de base de datos"},
    "usability_review": {"en": "Usability review", "es": "Revisión de usabilidad"},
    "criterion": {"en": "Criterion", "es": "Criterio"},
    "observed_result": {"en": "Observed result", "es": "Resultado observado"},
    "interpretation": {"en": "Interpretation", "es": "Interpretación"},
    "ease_of_use": {"en": "Ease of use", "es": "Facilidad de uso"},
    "ease_result": {"en": "One interface exposes five areas with sidebar navigation", "es": "Una interfaz ofrece cinco áreas mediante la navegación lateral"},
    "low_learning": {"en": "Low learning overhead", "es": "Poco esfuerzo de aprendizaje"},
    "clarity": {"en": "Clarity", "es": "Claridad"},
    "clarity_result": {"en": "Scores, categories, source snippets and IDs are displayed", "es": "Se muestran puntuaciones, categorías, fragmentos fuente e identificadores"},
    "interpretable": {"en": "Results can be interpreted and verified", "es": "Los resultados se pueden interpretar y verificar"},
    "navigation": {"en": "Navigation", "es": "Navegación"},
    "navigation_result": {"en": "Search, chatbot, graph and evaluation share session context", "es": "La búsqueda, el chatbot, el grafo y la evaluación comparten el contexto de sesión"},
    "exploration": {"en": "Integrated exploration is possible", "es": "Es posible explorar todo de forma integrada"},
    "grounding": {"en": "Grounding", "es": "Fundamentación"},
    "grounding_result": {"en": "Chat answers include repository IDs and categories", "es": "Las respuestas del chat incluyen identificadores y categorías del repositorio"},
    "unsupported_claims": {"en": "Reduces unsupported responses", "es": "Reduce las respuestas sin respaldo"},
    "executive_conclusion": {"en": "Executive conclusion", "es": "Conclusión ejecutiva"},
    "executive_summary": {
        "en": "The prototype can accelerate document discovery, support recurring IT incidents, reuse established fixes and help technicians train by following cited source documents. The main current limitation is exact-word TF-IDF matching: synonyms and ambiguous queries can miss relevant records. Production improvements should include embeddings, metadata/rbac, continuous human-labeled evaluation, freshness controls, and analytics for frequently unanswered questions.",
        "es": "El prototipo puede acelerar la búsqueda de documentos, apoyar la resolución de incidentes recurrentes de TI, reutilizar soluciones conocidas y facilitar la capacitación con documentos fuente citados. La principal limitación actual es la coincidencia literal de TF-IDF: los sinónimos y las consultas ambiguas pueden omitir registros relevantes. Para producción se recomiendan embeddings, metadatos y control de acceso, evaluación continua con etiquetas humanas, controles de vigencia y análisis de preguntas sin respuesta.",
    },
    "graph_kind_document": {"en": "Document", "es": "Documento"},
    "graph_kind_category": {"en": "Category", "es": "Categoría"},
    "graph_kind_topic": {"en": "Topic", "es": "Tema"},
    "graph_kind_system": {"en": "System", "es": "Sistema"},
    "graph_kind_technician": {"en": "Technician", "es": "Técnico"},
    "graph_kind_department": {"en": "Department", "es": "Departamento"},
    "category_policy": {"en": "Policy", "es": "Política"},
    "category_manual": {"en": "Manual", "es": "Manual"},
    "category_incident_report": {"en": "Incident report", "es": "Informe de incidente"},
    "category_kb_article": {"en": "Knowledge-base article", "es": "Artículo de conocimiento"},
    "category_technical_doc": {"en": "Technical document", "es": "Documento técnico"},
    "category_project_report": {"en": "Project report", "es": "Informe de proyecto"},
}


def t(key: str, language: str = "en") -> str:
    """Return a catalog string for the selected language."""
    return TEXT[key][language]


def category_label(category: str, language: str = "en") -> str:
    """Return a localized display label for a repository category."""
    return t(f"category_{category}", language)


def build_chat_response(hits, language: str = "en"):
    """Build a localized retrieval summary and preserve source text verbatim."""
    if not hits:
        return t("chat_no_evidence", language), []

    top_doc = hits[0][0]
    answer = (
        f"{t('chat_best_match', language)} "
        f"{top_doc['id']} — {top_doc['title']} "
        f"({category_label(top_doc['category'], language)}). "
        f"{t('chat_evidence_notice', language)}"
    )
    evidence = [
        {
            "id": doc["id"],
            "title": doc["title"],
            "excerpt": doc["text"],
        }
        for doc, _score in hits
    ]
    return answer, evidence
