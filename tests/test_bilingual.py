import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from common import load_documents  # noqa: E402
from language import TEXT, build_chat_response  # noqa: E402
from semantic_search import SemanticSearch, translate_query_to_english  # noqa: E402


class BilingualSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = load_documents()
        cls.search = SemanticSearch(cls.documents)

    def test_spanish_vpn_query_retrieves_english_incident(self):
        query = "¿Cómo soluciono un problema de conexión de VPN?"

        self.assertIn("connection problem", translate_query_to_english(query))
        hits = self.search.search(query, k=5, expand=True)

        self.assertIn("incident_report_01", [doc["id"] for doc, _score in hits])

    def test_english_vpn_query_still_retrieves_english_incident(self):
        hits = self.search.search(
            "A VPN certificate expired. What should an engineer check?",
            k=5,
            expand=True,
        )

        self.assertIn("incident_report_01", [doc["id"] for doc, _score in hits])

    def test_spanish_printer_query_retrieves_english_manual(self):
        query = "¿Cómo instalo una impresora de red?"
        hits = self.search.search(query, k=5, expand=True)

        self.assertIn("manual_05", [doc["id"] for doc, _score in hits])

    def test_spanish_chat_reply_and_english_evidence(self):
        hits = self.search.search("¿Cómo instalo una impresora de red?", k=3, expand=True)
        answer, evidence = build_chat_response(hits, "es")

        self.assertIn("El documento más relevante es", answer)
        self.assertIn("inglés original", answer)
        self.assertEqual(evidence[0]["excerpt"], hits[0][0]["text"])

    def test_english_chat_reply_remains_english(self):
        hits = self.search.search("How do I install a network printer?", k=3, expand=True)
        answer, _evidence = build_chat_response(hits, "en")

        self.assertIn("The most relevant document is", answer)
        self.assertIn("original English", answer)

    def test_empty_chat_reply_uses_selected_language(self):
        answer, evidence = build_chat_response([], "es")

        self.assertIn("No encontré suficiente evidencia", answer)
        self.assertEqual(evidence, [])

    def test_translation_catalog_has_both_languages_for_every_entry(self):
        self.assertTrue(all(set(entry) == {"en", "es"} for entry in TEXT.values()))


if __name__ == "__main__":
    unittest.main()
