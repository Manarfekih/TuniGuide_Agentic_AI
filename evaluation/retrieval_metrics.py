
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"

RESULTS_PATH = RESULTS_DIR / "raw_results.json"
OUTPUT_PATH = RESULTS_DIR / "retrieval_metrics.json"


def load_results():
    with RESULTS_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def get_expected_pages(sources):

    return {
        (source["filename"], page)
        for source in sources
        for page in source["pages"]
    }


def get_retrieved_pages(chunks):

    return {
        (chunk["source"], chunk["page"])
        for chunk in chunks
        if chunk.get("source") is not None
        and chunk.get("page") is not None
    }


def hit_rate_at_k(chunks, expected_sources, k=10):
    expected = get_expected_pages(expected_sources)

    if not expected:
        return None

    retrieved = get_retrieved_pages(chunks[:k])

    return int(bool(expected & retrieved))


def page_coverage_at_k(chunks, expected_sources, k=10):
    expected = get_expected_pages(expected_sources)

    if not expected:
        return None

    retrieved = get_retrieved_pages(chunks[:k])

    return round(
        len(expected & retrieved) / len(expected),
        4
    )


def mrr_at_k(chunks, expected_sources, k=10):

    expected = get_expected_pages(expected_sources)

    if not expected:
        return None

    for rank, chunk in enumerate(chunks[:k], start=1):

        page = (
            chunk.get("source"),
            chunk.get("page")
        )

        if page in expected:
            return round(1 / rank, 4)

    return 0.0


def evaluate_retrieval(result):

    if not result["answerable"]:
        return {
            "hit_rate@5": None,
            "page_coverage@5": None,
            "page_coverage@3": None,
            "mrr@5_before_reranking": None,
            "mrr@5_after_reranking": None,
        }

    expected = (
        result.get("required_sources")
        or result.get("expected_sources")
        or []
    )

    classic = result.get("classic_rag") or {}

    retrieved = classic.get("retrieved_chunks") or []
    reranked = classic.get("reranked_chunks") or []
    final_context = classic.get("final_context") or []

    return {
        "hit_rate@5": hit_rate_at_k(
            retrieved, expected
        ),

        "page_coverage@5": page_coverage_at_k(
            retrieved, expected
        ),

        "page_coverage@3": page_coverage_at_k(
            final_context, expected, 4
        ),

        "mrr@5_before_reranking": mrr_at_k(
            retrieved, expected
        ),

        "mrr@5_after_reranking": mrr_at_k(
            reranked, expected
        ),
    }


def average(values):
    values = [
        value for value in values
        if value is not None
    ]

    return (
        round(sum(values) / len(values), 4)
        if values else None
    )


def run_retrieval_evaluation():
    results = load_results()

    evaluated = []

    for result in results:
        evaluated.append({
            "id": result["id"],
            "question": result["question"],
            "answerable": result["answerable"],
            "metrics": evaluate_retrieval(result),
        })

    metric_names = [
        "hit_rate@5",
        "page_coverage@5",
        "page_coverage@3",
        "mrr@5_before_reranking",
        "mrr@5_after_reranking",
    ]

    summary = {
        metric: average([
            item["metrics"][metric]
            for item in evaluated
            if item["answerable"]
        ])
        for metric in metric_names
    }

    return evaluated, summary


def main():
    evaluated, summary = run_retrieval_evaluation()

    report = {
        "methodology": {
            "scope": "Classic RAG retrieval only.",
            "relevant_unit": "Document and page.",
            "unanswerable_questions": (
                "Excluded from retrieval metric averages."
            ),
        },
        "summary": summary,
        "individual_results": evaluated,
    }

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nRetrieval evaluation completed.")

    print("\nAverage retrieval metrics:")

    for metric, value in summary.items():
        print(f"{metric}: {value}")

    print(f"\nResults saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
