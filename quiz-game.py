# List of trivia questions with answers
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Paris", "London", "Madrid"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "Mars"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean"],
        "answer": "Pacific Ocean"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
        "answer": "William Shakespeare"
    },
    {
        "question": "What is the smallest prime number?",
        "options": ["1", "2", "3", "5"],
        "answer": "2"
    },
    {
        "question": "In what year did the Titanic sink?",
        "options": ["1912", "1920", "1905", "1925"],
        "answer": "1912"
    },
    {
        "question": "What is the chemical symbol for gold?",
        "options": ["Go", "Gd", "Au", "Ag"],
        "answer": "Au"
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Michelangelo"],
        "answer": "Leonardo da Vinci"
    },
    {
        "question": "What is the fastest land animal?",
        "options": ["Lion", "Cheetah", "Gazelle", "Ostrich"],
        "answer": "Cheetah"
    },
    {
        "question": "How many continents are there?",
        "options": ["5", "6", "7", "8"],
        "answer": "7"
    }
]


def display_question(question_num, question_data):
    """Display a question with multiple choice options."""
    print(f"\n{'='*60}")
    print(f"Question {question_num}: {question_data['question']}")
    print(f"{'='*60}")
    
    for i, option in enumerate(question_data['options'], 1):
        print(f"{i}. {option}")


def get_user_answer(question_data):
    """Get and validate user's answer."""
    while True:
        try:
            choice = int(input("\nEnter your answer (1-4): ").strip())
            if 1 <= choice <= len(question_data['options']):
                return question_data['options'][choice - 1]
            else:
                print(f"Please enter a number between 1 and {len(question_data['options'])}!")
        except ValueError:
            print("Invalid input! Please enter a number.")


def check_answer(user_answer, correct_answer):
    """Check if the user's answer is correct."""
    return user_answer.lower() == correct_answer.lower()


def display_results(score, total):
    """Display final quiz results."""
    percentage = (score / total) * 100
    
    print(f"\n\n{'='*60}")
    print("QUIZ COMPLETE!")
    print(f"{'='*60}")
    print(f"Your Score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")
    print(f"{'='*60}")
    
    if percentage == 100:
        print("🏆 Perfect Score! You're a trivia master!")
    elif percentage >= 80:
        print("🌟 Excellent! You did great!")
    elif percentage >= 60:
        print("👍 Good job! Keep it up!")
    elif percentage >= 40:
        print("📚 Not bad! Study a bit more.")
    else:
        print("💪 Keep learning! You'll do better next time.")


def run_quiz():
    """Run the main quiz game."""
    print("\n" + "="*60)
    print("WELCOME TO THE TRIVIA QUIZ GAME!")
    print("="*60)
    print(f"You will be asked {len(questions)} questions.")
    print("Select the correct answer from the given options.")
    
    score = 0
    results = []
    
    for i, question_data in enumerate(questions, 1):
        display_question(i, question_data)
        user_answer = get_user_answer(question_data)
        
        if check_answer(user_answer, question_data['answer']):
            print(f"✓ Correct! The answer is: {question_data['answer']}")
            score += 1
            results.append(True)
        else:
            print(f"✗ Wrong! The correct answer is: {question_data['answer']}")
            results.append(False)
    
    display_results(score, len(questions))
    
    # Show detailed results
    print("\nDetailed Results:")
    print("-" * 60)
    for i, (question_data, correct) in enumerate(zip(questions, results), 1):
        status = "✓" if correct else "✗"
        print(f"{i}. {status} {question_data['question']}")


def main():
    """Main function to run the quiz game."""
    while True:
        run_quiz()
        
        play_again = input("\n\nWould you like to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("\nThank you for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
