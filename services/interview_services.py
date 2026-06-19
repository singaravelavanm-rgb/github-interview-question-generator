from services.ai_services import ask_ai


def generate_questions(github_data):
    profile = github_data.get("profile", {})
    repos = github_data.get("repos", [])

    if not isinstance(profile, dict):
        raise RuntimeError("GitHub profile data is missing or invalid.")

    if not isinstance(repos, list):
        raise RuntimeError("GitHub repository data is missing or invalid.")

    repo_names = [repo.get("name", "Unnamed") for repo in repos[:10] if isinstance(repo, dict)]

    prompt = f"""
Analyze this GitHub profile.

Name: {profile.get('name', 'Unknown')}
Bio: {profile.get('bio', 'No bio provided')}
Followers: {profile.get('followers', 0)}
Repositories: {repo_names}

Generate:

1. Skill Analysis
2. Experience Level
3. 10 Technical Questions
4. 5 HR Questions
5. Learning Recommendations
"""

    return ask_ai(prompt)