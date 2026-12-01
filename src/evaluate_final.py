"""Final prototype evaluation: retrieval, recommendation, and chatbot evidence."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from sklearn.metrics import precision_score, recall_score

sys.path.insert(0, str(Path(__file__).parent))
from common import load_documents  # noqa: E402
from semantic_search import SemanticSearch, expand_query  # noqa: E402


ROOT = Path(__file__).resolve().parent.parent

RECOMMENDATION_TESTS = [
    ("VPN connection problem", "kb_article_01", "kb_article"),
    ("printer offline installation setup", "manual_05", "manual"),
    ("ransomware laptop malicious attachment", "incident_report_04", "incident_report"),
]

CHAT_TESTS = [
    ("A VPN certificate expired. What should an engineer check?", "incident_report_01"),
    ("How do I install a network printer?", "manual_05"),
    ("How should a support team handle ransomware?", "incident_report_04"),
]


def evaluate_recommendations() -> list[dict[str, object]]:
    docs = load_documents()
    engine = SemanticSearch(docs)
    rows = []
    y_true = []
    y_pred = []
    for query, expected_id, expected_category in RECOMMENDATION_TESTS:
        hits = engine.search(expand_query(query), k=5, expand=False)
        hit_ids = [doc["id"] for doc, _ in hits]
        relevant = expected_id in hit_ids
        top_category = hits[0][0]["category"] if hits else None
        y_true.append(1)
        y_pred.append(int(relevant))
        rows.append({
            "question": query,
            "expected_document": expected_id,
            "retrieved_document_ids": ", ".join(hit_ids),
            "top_category": top_category,
            "expected_category": expected_category,
            "relevant": relevant,
            "top_similarity": hits[0][1] if hits else 0.0,
        })
    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)
    return rows, precision, recall


def evaluate_chatbot_queries() -> list[dict[str, object]]:
    engine = SemanticSearch(load_documents())
    rows = []
    for question, expected_id in CHAT_TESTS:
        hits = engine.search(expand_query(question), k=3, expand=False)
        hit_ids = [doc["id"] for doc, _ in hits]
        rows.append({
            "question": question,
            "expected_document": expected_id,
            "retrieved_document_ids": ", ".join(hit_ids),
            "answer_grounded": expected_id in hit_ids,
            "first_similarity": hits[0][1] if hits else 0.0,
        })
    return rows


def main() -> int:
    recommendation_rows, precision, recall = evaluate_recommendations()
    chat_rows = evaluate_chatbot_queries()

    print("=== Recommendation evaluation ===")
    for row in recommendation_rows:
        print(
            f"- {row['question']}: relevant={row['relevant']}, "
            f"retrieved={row['retrieved_document_ids']}, "
            f"top_similarity={row['top_similarity']:.3f}"
        )
    print(f"Precision@5: {precision:.3f}")
    print(f"Recall@5:    {recall:.3f}")

    print("\n=== Chatbot grounding evidence ===")
    for row in chat_rows:
        print(
            f"- {row['question']}: grounded={row['answer_grounded']}, "
            f"retrieved={row['retrieved_document_ids']}"
        )

    evidence_dir = ROOT / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    with (evidence_dir / "final_recommendation_evaluation.csv").open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(file, fieldnames=list(recommendation_rows[0].keys()))
        writer.writeheader()
        writer.writerows(recommendation_rows)
    with (evidence_dir / "final_chatbot_evidence.csv").open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(file, fieldnames=list(chat_rows[0].keys()))
        writer.writeheader()
        writer.writerows(chat_rows)

    print("\nEvidence saved to evidence/final_recommendation_evaluation.csv")
    print("Evidence saved to evidence/final_chatbot_evidence.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
