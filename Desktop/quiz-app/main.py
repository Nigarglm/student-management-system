questions = [
    {
        "question": "Python is what type of language?",
        "answer": "programming"
    },
    {
        "question": "What keyword creates a function?",
        "answer": "def"
    },
    {
        "question": "What does AI stand for?",
        "answer": "artificial intelligence"
    }
]


score = 0


for q in questions:

    print("\n", q["question"])
    answer = input("Answer: ").lower()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")


print(
    f"\nYour score: {score}/{len(questions)}"
)