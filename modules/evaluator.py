import re
import ollama


def evaluate_answer(role, question, answer):
    prompt = f"""
    You are an expert technical interview evaluator.

    Evaluate the following candidate's answer.

    Job Role: {role}

    Interview Question:
    {question}

    Candidate Answer:
    {answer}

    Start your response with these exact three lines using numbers out of 10:
    Technical Score: <score>/10
    Communication Score: <score>/10
    Overall Score: <score>/10

    Then provide clearly labeled sections:
    ### Strengths
    ### Weaknesses
    ### Suggestions for Improvement
    ### Ideal Sample Answer

    Be fair and constructive. Do not give high scores to incorrect or irrelevant answers.
    """

    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )
        return response["message"]["content"]
    except Exception as e:
        return f"Error evaluating answer: {str(e)}"


def _extract_score(pattern, text, default=5.0):
    match = re.search(pattern, text, re.IGNORECASE)
    if not match:
        return default
    val = float(match.group(1))
    return max(0.0, min(10.0, round(val, 1)))


def parse_scores(evaluation_text):
    tech = _extract_score(
        r"Technical(?:\s+Knowledge)?\s*Score\s*[:\-–]?\s*(\d+(?:\.\d+)?)\s*(?:/\s*10)?",
        evaluation_text,
        default=5.0,
    )
    comm = _extract_score(
        r"Communication(?:\s+Skills)?\s*Score\s*[:\-–]?\s*(\d+(?:\.\d+)?)\s*(?:/\s*10)?",
        evaluation_text,
        default=5.0,
    )
    overall = _extract_score(
        r"Overall(?:\s+Performance)?\s*Score\s*[:\-–]?\s*(\d+(?:\.\d+)?)\s*(?:/\s*10)?",
        evaluation_text,
        default=round((tech + comm) / 2, 1),
    )
    return tech, comm, overall