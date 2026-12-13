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

    Return the questions in a numbered list.
    """

    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:
        return f"Error generating questions: {str(e)}"