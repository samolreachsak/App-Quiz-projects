# main.py - Menu and Integration

from question_bank import get_categories, load_questions
from quiz_engine import run_quiz
from scoring_history import save_score, show_history


def show_menu():
    print("\n===== QUIZ APPLICATION =====")
    print("1. Start Quiz")
    print("2. View History")
    print("3. Exit") 


def choose_category():
    categories = get_categories()
    if not categories:
        print("No categories found.")
        return None

    print("\n===== CATEGORIES =====")
    for number, category in enumerate(categories, start=1):
        print(f"{number}. {category}")

    while True:
        choice = input(f"Choose a category (1-{len(categories)}): ").strip()
        if choice.isdecimal() and 1 <= int(choice) <= len(categories):
            category = categories[int(choice) - 1]
            if load_questions(category, 1):
                return category
            print("That category has no questions. Please choose another.")
        else:
            print("Invalid choice.")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            name = input("Enter your name: ").strip()
            category = choose_category()
            if category is None:
                continue
            questions = load_questions(category)
            score = run_quiz(questions, category)
            save_score(name, category, score, len(questions))
            print(f"{name}, your score is {score}/{len(questions)}")
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()