"""Final prototype evaluation: retrieval, recommendation, and chatbot evidence."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import load_documents  # noqa: E402
from semantic_search import SemanticSearch, expand_query  # noqa: E402


ROOT = Path(__file__).resolve().parent.parent
RECOMMENDATION_K = 5
RELEVANCE_LIMITATION = (
    "Only the expected document is labeled relevant for each query; "
    "other retrieved documents are unjudged."
)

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


def evaluate_recommendations() -> tuple[list[dict[str, object]], float, float, float]:
    docs = load_documents()
    engine = SemanticSearch(docs)
    rows = []
    precision_scores = []
    recall_scores = []
    hit_scores = []
    for query, expected_id, expected_category in RECOMMENDATION_TESTS:
        hits = engine.search(expand_query(query), k=RECOMMENDATION_K, expand=False)
        hit_ids = [doc["id"] for doc, _ in hits]
        relevant_retrieved = int(expected_id in hit_ids)
        precision_at_k = relevant_retrieved / RECOMMENDATION_K
        recall_at_k = relevant_retrieved
        hit_at_k = relevant_retrieved
        top_category = hits[0][0]["category"] if hits else None
        precision_scores.append(precision_at_k)
        recall_scores.append(recall_at_k)
        hit_scores.append(hit_at_k)
        rows.append({
            "question": query,
            "expected_document": expected_id,
            "retrieved_document_ids": ", ".join(hit_ids),
            "top_category": top_category,
            "expected_category": expected_category,
            "relevant_retrieved": relevant_retrieved,
            "precision_at_5": precision_at_k,
            "recall_at_5": recall_at_k,
            "hit_at_5": hit_at_k,
            "relevance_judgment": RELEVANCE_LIMITATION,
            "top_similarity": hits[0][1] if hits else 0.0,
        })
    test_count = len(rows)
    precision = sum(precision_scores) / test_count
    recall = sum(recall_scores) / test_count
    hit_rate = sum(hit_scores) / test_count
    return rows, precision, recall, hit_rate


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
    recommendation_rows, precision, recall, hit_rate = evaluate_recommendations()
    chat_rows = evaluate_chatbot_queries()

    print("=== Recommendation evaluation ===")
    for row in recommendation_rows:
        print(
            f"- {row['question']}: relevant_retrieved={row['relevant_retrieved']}, "
            f"retrieved={row['retrieved_document_ids']}, "
            f"top_similarity={row['top_similarity']:.3f}"
        )
    print(f"Precision@{RECOMMENDATION_K}: {precision:.3f}")
    print(f"Recall@{RECOMMENDATION_K}:    {recall:.3f}")
    print(f"HitRate@{RECOMMENDATION_K}:   {hit_rate:.3f}")
    print(f"Relevance limitation: {RELEVANCE_LIMITATION}")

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
