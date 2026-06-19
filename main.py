import sys

from services.github_services import get_github_data
from services.interview_services import generate_questions


def main():
    username = sys.argv[1] if len(sys.argv) > 1 else input("Enter GitHub Username: ").strip()

    if not username:
        print("Please provide a GitHub username.")
        return

    try:
        print("\nAnalyzing profile...\n")
        github_data = get_github_data(username)
        result = generate_questions(github_data)
        print(result)
    except Exception as error:
        print(f"An error occurred while analyzing {username}: {error}")


if __name__ == "__main__":
    main()