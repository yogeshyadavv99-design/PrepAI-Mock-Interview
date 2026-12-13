from modules.questions import generate_questions

questions = generate_questions(
    role="Python Developer",
    experience="Beginner",
    category="Technical"
)

print("\nGENERATED INTERVIEW QUESTIONS\n")
print(questions)