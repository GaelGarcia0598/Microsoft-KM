import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import evaluate_final  # noqa: E402


class RecommendationMetricTests(unittest.TestCase):
    def test_fixed_k_metrics_count_missing_slots_as_nonrelevant(self):
        searches = Mock()
        searches.search.side_effect = [
            [
                ({"id": "kb_article_01", "category": "kb_article"}, 0.9),
                ({"id": "other_01", "category": "manual"}, 0.8),
            ],
            [
                ({"id": "other_02", "category": "manual"}, 0.9),
                ({"id": "other_03", "category": "manual"}, 0.8),
                ({"id": "other_04", "category": "manual"}, 0.7),
            ],
            [
                ({"id": "incident_report_04", "category": "incident_report"}, 0.9),
                ({"id": "other_05", "category": "manual"}, 0.8),
                ({"id": "other_06", "category": "manual"}, 0.7),
                ({"id": "other_07", "category": "manual"}, 0.6),
                ({"id": "other_08", "category": "manual"}, 0.5),
            ],
        ]
        with (
            patch.object(evaluate_final, "load_documents", return_value=[]),
            patch.object(evaluate_final, "SemanticSearch", return_value=searches),
        ):
            rows, precision, recall, hit_rate = evaluate_final.evaluate_recommendations()

        self.assertAlmostEqual(precision, 2 / 15)
        self.assertAlmostEqual(recall, 2 / 3)
        self.assertAlmostEqual(hit_rate, 2 / 3)
        self.assertEqual([row["precision_at_5"] for row in rows], [0.2, 0.0, 0.2])
        self.assertEqual([row["hit_at_5"] for row in rows], [1, 0, 1])
        self.assertTrue(all("unjudged" in row["relevance_judgment"] for row in rows))
        self.assertTrue(all(call.kwargs["k"] == 5 for call in searches.search.call_args_list))


if __name__ == "__main__":
    unittest.main()
