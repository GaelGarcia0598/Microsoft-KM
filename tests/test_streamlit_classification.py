import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_TEXT = (
    "Employees must not share their credentials. "
    "Failure to comply may result in sanctions."
)


class StreamlitClassificationTests(unittest.TestCase):
    def test_classification_is_available_in_english_and_spanish(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
        app.sidebar.radio[0].set_value("Classify text").run()
        app.text_area[0].set_value(SAMPLE_TEXT)
        app.button[0].click().run()

        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].label, "Predicted category")
        self.assertEqual(app.metric[0].value, "Policy")
        self.assertEqual(len(app.dataframe), 1)

        app.sidebar.radio[0].set_value("Evaluation").run()
        metrics = {metric.label: metric.value for metric in app.metric}
        self.assertEqual(metrics["Precision@5"], "20.0%")
        self.assertEqual(metrics["Recall@5"], "100.0%")
        self.assertEqual(metrics["HitRate@5"], "100.0%")

        app.sidebar.selectbox[0].set_value("Español").run()
        app.sidebar.radio[0].set_value("Clasificar texto").run()
        app.text_area[0].set_value(SAMPLE_TEXT)
        app.button[0].click().run()

        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].label, "Categoría predicha")
        self.assertEqual(app.metric[0].value, "Política")

        app.sidebar.radio[0].set_value("Evaluación").run()
        metrics = {metric.label: metric.value for metric in app.metric}
        self.assertEqual(metrics["Precisión@5"], "20.0%")
        self.assertEqual(metrics["Exhaustividad@5"], "100.0%")
        self.assertEqual(metrics["Tasa de aciertos@5"], "100.0%")


if __name__ == "__main__":
    unittest.main()
