import re
import ollama


def generate_questions(role, experience, category):
    prompt = f"""
    You are an experienced technical interviewer.

    Generate 5 interview questions for the following candidate:

    Job Role: {role}
    Experience Level: {experience}
    Interview Category: {category}

    Requirements:
    1. Generate exactly 5 questions.
    2. Questions must match the selected experience level.
    3. Include practical and conceptual questions.
    4. Avoid repetitive questions.
    5. Make questions relevant to the selected job role.
    6. Return ONLY a clean numbered list (1. to 5.) with no extra intro or closing text.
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
        return f"Error generating questions: {str(e)}"


def parse_questions(questions_text):
    if not questions_text or questions_text.startswith("Error generating questions:"):
        return []

    parsed = []
    for line in questions_text.splitlines():
        line = line.strip()
        if not line:
            continue
        cleaned = re.sub(r"^\d+[\.\)\-:]\s*", "", line)
        if cleaned != line:
            parsed.append(cleaned)
    return parsed