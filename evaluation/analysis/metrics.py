
from collections import defaultdict

from ..answer_quality import evaluate_answer_correctness


def is_refusal(answer):

    markers = (
        "don't have enough information",
        "do not have enough information",
        "not enough information",
        "insufficient information",
        "insufficient evidence",
        "could not verify",
        "cannot verify",
        "can't verify",
        "unable to verify",
        "cannot confirm",
        "can't confirm",
        "unable to confirm",
        "cannot answer",
        "can't answer",
        "unable to answer",
        "no information available",
        "not available in the documents",
    )

    answer = (answer or "").lower()

    return any(marker in answer for marker in markers)


def evaluate_result(item, result):
    """Evaluate one system's response to one question."""

    answer = result.get("answer") or ""
    answerable = item["answerable"]

    has_answer = bool(answer.strip())
    refused = is_refusal(answer)

    fact_result = (
        evaluate_answer_correctness(item["id"], answer)
        if answerable else None
    )

    return {
        "answer_quality": (
            fact_result["score"] if fact_result else None
        ),
        "matched_facts": (
            fact_result["matched_facts"] if fact_result else []
        ),
        "missing_facts": (
            fact_result["missing_facts"] if fact_result else []
        ),
        "has_answer": has_answer,
        "refused": refused,
    }


def average(values):
    """Calculate an average while ignoring unavailable values."""

    values = [value for value in values if value is not None]

    return round(sum(values) / len(values), 4) if values else None


def aggregate(rows, group_keys):
    """Aggregate evaluation metrics by system or question category."""

    groups = defaultdict(list)

    for row in rows:
        key = tuple(row[key] for key in group_keys)
        groups[key].append(row)

    output = []

    for key, group in groups.items():

        answerable = [
            row for row in group if row["answerable"]
        ]

        unanswerable = [
            row for row in group if not row["answerable"]
        ]

        summary = dict(zip(group_keys, key))

        summary.update({
            "questions": len(group),

            "answerable_questions": len(answerable),

            "unanswerable_questions": len(unanswerable),

            "answer_quality": average([
                row["answer_quality"] for row in answerable
            ]),

            "answerable_answer_rate": average([
                int(row["has_answer"] and not row["refused"])
                for row in answerable
            ]),

            "correct_refusal_rate": average([
                int(row["refused"])
                for row in unanswerable
            ]),

            "average_execution_time_seconds": average([
                row["execution_time_seconds"] for row in group
            ]),
        })

        output.append(summary)

    return sorted(
        output,
        key=lambda row: tuple(
            str(row[key]) for key in group_keys
        )
    )
