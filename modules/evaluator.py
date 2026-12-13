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

    Evaluate the answer based on:

    1. Technical Knowledge (score out of 10)
    2. Communication Skills (score out of 10)
    3. Overall Performance (score out of 10)

    Also provide:

    4. Strengths
    5. Weaknesses
    6. Suggestions for improvement
    7. An ideal sample answer

    Be fair and constructive.
    Do not give high scores to incorrect or irrelevant answers.

    Present the evaluation in a clear format.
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
        return f"Error evaluating answer: {str(e)}"