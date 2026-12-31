
import re


def normalize_text(text):
    text = (text or "").lower()

    # Convert numbers such as 35,000 into 35000.
    text = re.sub(r"(?<=\d),(?=\d)", "", text)

    # Remove punctuation and normalize spaces.
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


REQUIRED_FACTS = {
    "carthage_simple_001": [
        ["1979"]
    ],

    "el_jem_simple_001": [
        ["35000"]
    ],

    "medina_reformulated_001": [
        ["architecture", "architectural"],
        ["urbanism", "urban fabric"],
        ["socio cultural changes", "socio cultural change"],
        ["economic change", "socio economic change"],
        ["almohads"],
        ["hafsids"]
    ],

    "djerba_complex_001": [
        ["dispersed"],
        ["water scarce"],
        ["self sustainable", "self sufficiency"]
    ],

    "carthage_complex_001": [
        ["phoenico punic"],
        ["roman"],
        ["paleochristian"],
        ["arab"]
    ],

    "multi_document_001": [
        ["1979"],
        ["2023"],
        ["ii"],
        ["iii"],
        ["vi"],
        ["v"]
    ],

    "multi_document_002": [
        ["medina of tunis"],
        ["700"],
        ["amphitheatre of el jem"],
        ["35000"]
    ]
}


def evaluate_answer_correctness(question_id, answer):

    required_facts = REQUIRED_FACTS.get(question_id)

    if not required_facts:
        return None

    normalized_answer = normalize_text(answer)

    matched_facts = []
    missing_facts = []

    for alternatives in required_facts:

        matched = any(
            re.search(
                r"(?<!\w)" + re.escape(normalize_text(fact)) + r"(?!\w)",
                normalized_answer
            )
            for fact in alternatives
        )

        if matched:
            matched_facts.append(alternatives[0])
        else:
            missing_facts.append(alternatives[0])

    score = len(matched_facts) / len(required_facts)

    return {
        "score": round(score, 4),
        "matched_facts": matched_facts,
        "missing_facts": missing_facts
    }
