"""Basic semantic search: TF-IDF vectors + cosine similarity.

Usage:
    python src/semantic_search.py "how do I fix a VPN connection problem" -k 5
    python src/semantic_search.py "laptop slow" --expand     # ontology-based query expansion
    python src/semantic_search.py                            # runs demo queries
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sys.path.insert(0, str(Path(__file__).parent))
from common import load_documents  # noqa: E402

# Ontology concept -> related terms. Used for optional query expansion so that
# a query using one term also matches documents that use a related term.
CONCEPT_LEXICON = {
    "vpn": ["remote access", "tunnel", "gateway", "certificate"],
    "slow": ["performance", "freeze", "disk usage", "startup"],
    "email": ["outlook", "mail", "exchange", "mailbox", "smtp"],
    "wifi": ["wireless", "access point", "network", "dhcp"],
    "password": ["credentials", "authentication", "account", "locked"],
    "attack": ["ransomware", "phishing", "malicious", "security"],
    "crash": ["outage", "downtime", "unavailable", "stopped responding"],
    "backup": ["restore", "recovery", "retention", "storage"],
}

SPANISH_QUERY_TRANSLATIONS = {
    "problemas de conexion": "connection problems",
    "problema de conexion": "connection problem",
    "conexion a la vpn": "vpn connection",
    "conexion vpn": "vpn connection",
    "conectarse a la vpn": "connect to vpn",
    "conectar a la vpn": "connect to vpn",
    "no puedo conectarme": "cannot connect",
    "no se conecta": "cannot connect",
    "no funciona": "not working",
    "certificado vencido": "expired certificate",
    "certificado expirado": "expired certificate",
    "impresora de red": "network printer",
    "instalar una impresora": "install a printer",
    "instalar impresora": "install printer",
    "restablecer contrasena": "reset password",
    "cambiar contrasena": "change password",
    "cuenta bloqueada": "account locked",
    "bloqueo de cuenta": "account lockout",
    "correo electronico": "email",
    "copia de seguridad": "backup",
    "base de datos": "database",
    "archivo adjunto": "attachment",
    "red privada virtual": "vpn",
    "contrasena": "password",
    "certificado": "certificate",
    "conexion": "connection",
    "impresora": "printer",
    "instalar": "install",
    "controlador": "driver",
    "toner": "toner",
    "papel": "paper",
    "bloqueada": "locked",
    "bloqueado": "locked",
    "restablecer": "reset",
    "cambiar": "change",
    "inicio de sesion": "login",
    "autenticacion": "authentication",
    "correo": "email",
    "buzon": "mailbox",
    "inalambrica": "wireless",
    "inalambrico": "wireless",
    "ataque": "attack",
    "malicioso": "malicious",
    "maliciosa": "malicious",
    "adjunto": "attachment",
    "restaurar": "restore",
    "servidor": "server",
    "lento": "slow",
    "lenta": "slow",
    "rendimiento": "performance",
    "problema": "problem",
    "ayuda": "support",
    "red": "network",
    "wifi": "wifi",
}


def _remove_accents(text: str) -> str:
    normalized = unicodedata.normalize("NFD", text)
    return "".join(char for char in normalized if unicodedata.category(char) != "Mn")


def translate_query_to_english(query: str) -> str:
    """Translate supported Spanish IT-support terms into corpus vocabulary."""
    translated = _remove_accents(query)
    for spanish, english in sorted(
        SPANISH_QUERY_TRANSLATIONS.items(), key=lambda item: len(item[0]), reverse=True
    ):
        translated = re.sub(
            rf"(?<!\w){re.escape(spanish)}(?!\w)",
            english,
            translated,
            flags=re.IGNORECASE,
        )
    return translated


def expand_query(query: str) -> str:
    query = translate_query_to_english(query)
    q = query.lower()
    extra = [t for key, related in CONCEPT_LEXICON.items() if key in q for t in related]
    return f"{query} {' '.join(extra)}" if extra else query


class SemanticSearch:
    def __init__(self, docs):
        self.docs = docs
        self.vectorizer = TfidfVectorizer(lowercase=True, stop_words="english",
                                          ngram_range=(1, 2), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform([d["text"] for d in docs])

    def search(self, query, k=5, expand=False):
        if expand:
            query = expand_query(query)
        else:
            query = translate_query_to_english(query)
        qvec = self.vectorizer.transform([query])             # query -> TF-IDF vector
        scores = cosine_similarity(qvec, self.matrix)[0]      # cosine similarity
        order = scores.argsort()[::-1][:k]
        return [(self.docs[i], float(scores[i])) for i in order if scores[i] > 0]


def show(engine, query, k, expand):
    print(f'\nQuery: "{query}"' + ("  [ontology expansion ON]" if expand else ""))
    hits = engine.search(query, k, expand)
    if not hits:
        print("  No relevant documents found.")
    for rank, (doc, score) in enumerate(hits, 1):
        print(f"  {rank}. [{score:.3f}] ({doc['category']}) {doc['title']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", help="Natural language query")
    ap.add_argument("-k", type=int, default=5, help="Number of results")
    ap.add_argument("--expand", action="store_true", help="Expand the query with ontology concepts")
    args = ap.parse_args()

    engine = SemanticSearch(load_documents())
    print(f"Index built: {len(engine.docs)} documents, {len(engine.vectorizer.vocabulary_)} TF-IDF terms")
    queries = [args.query] if args.query else [
        "how do I fix a VPN connection problem",
        "what is the procedure when a user forgets or must change a password",
        "ransomware attack on a laptop",
        "steps to install a printer",
        "database server down because of disk full",
        "customer satisfaction and SLA results",
    ]
    for q in queries:
        show(engine, q, args.k, args.expand)
    if not args.query:
        show(engine, "my laptop is very slow", args.k, False)
        show(engine, "my laptop is very slow", args.k, True)


if __name__ == "__main__":
    main()
