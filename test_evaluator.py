from modules.evaluator import evaluate_answer


role = "Python Developer"

question = "What is the difference between a list and a tuple in Python?"

answer = """
A list is mutable, which means we can modify it.
A tuple is immutable, which means we cannot modify it
after creation.
"""


feedback = evaluate_answer(role, question, answer)

print("\nAI INTERVIEW EVALUATION\n")
print(feedback)