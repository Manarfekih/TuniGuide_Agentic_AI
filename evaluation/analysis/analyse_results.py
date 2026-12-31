
import json
from pathlib import Path

from .metrics import evaluate_result, aggregate
from .report import write_json, make_charts


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"

DATASET_PATH = ROOT / "dataset.json"
RAW_RESULTS_PATH = RESULTS_DIR / "raw_results.json"

SYSTEMS = {
    "classic_rag": "Classic RAG",
    "agentic_system": "Full Agentic System",
}


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_rows(records, categories):

    rows = []

    for item in records:

        question_id = item["id"]
        category = categories.get(question_id, "unknown")

        for system_key, system_name in SYSTEMS.items():

            result = item.get(system_key) or {}

            evaluation = evaluate_result(item, result)

            rows.append({
                "id": question_id,
                "question": item["question"],
                "category": category,
                "system": system_key,
                "system_name": system_name,
                "answer": result.get("answer", ""),
                "answerable": item["answerable"],

                "answer_quality": evaluation["answer_quality"],
                "matched_facts": evaluation["matched_facts"],
                "missing_facts": evaluation["missing_facts"],

                "has_answer": evaluation["has_answer"],
                "refused": evaluation["refused"],

                "execution_time_seconds": result.get(
                    "execution_time"
                ),

                "selected_agents": result.get(
                    "selected_agents", []
                ),

                "error": result.get("error"),
            })

    return rows


def main():

    RESULTS_DIR.mkdir(exist_ok=True)

    dataset = load_json(DATASET_PATH)
    records = load_json(RAW_RESULTS_PATH)

    categories = {
        item["id"]: item.get("category", "unknown")
        for item in dataset["questions"]
    }

    rows = build_rows(records, categories)

    summary = aggregate(
        rows,
        ["system", "system_name"]
    )

    category_comparison = aggregate(
        rows,
        ["category", "system", "system_name"]
    )

    report = {
        "methodology": {
            "answer_quality": (
                "Required-fact coverage on answerable questions."
            ),
            "answerable_answer_rate": (
                "Proportion of answerable questions receiving "
                "a non-empty, non-refusal answer."
            ),
            "correct_refusal_rate": (
                "Proportion of unanswerable questions correctly refused."
            ),
            "execution_time": (
                "Average measured response time in seconds."
            ),
            "hallucination_rate": (
                "Not measured. Unsupported factual claims were "
                "not independently evaluated."
            ),
            "evaluation_limitations": (
                "The benchmark contains only eight manually verified "
                "questions. Results are preliminary and not "
                "statistically representative. Answer quality uses "
                "required-fact matching rather than full semantic "
                "evaluation."
            ),
            "retrieval_metrics": (
                "Evaluated separately for Classic RAG only."
            ),
        },

        "summary": summary,
        "category_comparison": category_comparison,
        "individual_results": rows,
    }

    output_path = RESULTS_DIR / "comparison_report.json"

    write_json(output_path, report)

    make_charts(
        summary,
        RESULTS_DIR / "comparison.png"
    )

    print("\nComparison completed.")
    print(f"Report saved to: {output_path}")

    print("\nOverall results:")

    for result in summary:
        print(f"\n{result['system_name']}")
        print(
            "Answer quality:",
            result["answer_quality"]
        )
        print(
            "Answerable answer rate:",
            result["answerable_answer_rate"]
        )
        print(
            "Correct refusal rate:",
            result["correct_refusal_rate"]
        )
        print(
            "Average execution time:",
            result["average_execution_time_seconds"],
            "seconds"
        )


if __name__ == "__main__":
    main()
