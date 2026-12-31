
import json
import time
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from rag.generation import answer_question
from graph.workflow import ask_agentic_system


EVALUATION_DIR = BASE_DIR / "evaluation"
DATASET_PATH = EVALUATION_DIR / "dataset.json"
RESULTS_DIR = EVALUATION_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)


def load_dataset():
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)["questions"]


def measure_execution(function, question):
    start = time.perf_counter()
    result = function(question)
    elapsed = time.perf_counter() - start

    return result, round(elapsed, 3)


def compact_chunks(chunks):
    compacted = []

    for chunk in chunks or []:
        compacted.append({
            "id": chunk.get("id"),
            "source": chunk.get("source"),
            "page": chunk.get("page"),
            "score": chunk.get("score"),
            "rerank_score": chunk.get("rerank_score")
        })

    return compacted


def evaluate_classic_rag(question):
    try:
        result, execution_time = measure_execution(
            answer_question, question
        )

        return {
            "answer": result.get("answer", ""),
            "sources": result.get("sources", []),
            "retrieved_chunks": compact_chunks(
                result.get("retrieved_chunks", [])
            ),
            "reranked_chunks": compact_chunks(
                result.get("reranked_chunks", [])
            ),
            "final_context": compact_chunks(
                result.get("chunks", [])
            ),
            "execution_time": execution_time,
            "error": None
        }

    except Exception as error:
        return {
            "answer": "",
            "sources": [],
            "retrieved_chunks": [],
            "reranked_chunks": [],
            "final_context": [],
            "execution_time": None,
            "error": str(error)
        }


def evaluate_agentic_system(question):
    try:
        result, execution_time = measure_execution(
            ask_agentic_system, question
        )

        return {
            "answer": result.get("answer", ""),
            "selected_agents": result.get("selected_agents", []),
            "execution_time": execution_time,
            "error": (
                result.get("synthesis_error")
                or result.get("routing_error")
                or None
            )
        }

    except Exception as error:
        return {
            "answer": "",
            "selected_agents": [],
            "execution_time": None,
            "error": str(error)
        }


def run_evaluation():
    questions = load_dataset()
    all_results = []

    for index, item in enumerate(questions, start=1):
        question = item["question"]

        print("\n" + "=" * 60)
        print(f"Question {index}/{len(questions)}")
        print(question)

        classic_result = evaluate_classic_rag(question)
        agentic_result = evaluate_agentic_system(question)

        record = {
            "id": item["id"],
            "question": question,
            "expected_sources": item["expected_sources"],
            "required_sources": item.get("required_sources", []),
            "answerable": item["answerable"],
            "classic_rag": classic_result,
            "agentic_system": agentic_result
        }

        all_results.append(record)

        print("\nClassic RAG:", classic_result["answer"])
        print("\nFull Agentic System:", agentic_result["answer"])
        print("\nSelected agents:", agentic_result["selected_agents"])

    output_path = RESULTS_DIR / "raw_results.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4, ensure_ascii=False)

    print("\nEvaluation completed.")
    print(f"Results saved to: {output_path}")


if __name__ == "__main__":
    run_evaluation()
