# GitHub Profile Analyzer

This project analyzes a GitHub user's profile and generates interview-style questions using AI.

## What it does

The script:
- fetches a GitHub user's profile and recent repositories,
- sends the data to an AI model,
- returns:
  - skill analysis,
  - experience level,
  - 10 technical questions,
  - 5 HR questions,
  - learning recommendations.

## Project structure

- `main.py` — entry point for the CLI
- `services/github_services.py` — fetches GitHub profile and repo data
- `services/interview_services.py` — builds the prompt for the AI
- `services/ai_services.py` — calls the AI API
- `config/setting.py` — loads environment settings

## Setup

1. Install dependencies:
   ```bash
   pip install requests openai python-dotenv
   ```

2. Create a `.env` file in the project root with your API key:
   ```env
   GROQ_API_KEY=your_api_key_here
   ```

## Run the program

From the project root:

```bash
python main.py <github_username>
```

Example:

```bash
python main.py torvalds
```

If you do not provide a username, the script will ask you to enter one.

## Notes

- The GitHub API is used to read public profile and repository information.
- The AI response depends on the validity of the API key and network access.
