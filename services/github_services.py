import requests


HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "GitHub-Profile-Analyzer",
}


def get_github_data(username):
    profile_url = f"https://api.github.com/users/{username}"
    repo_url = f"https://api.github.com/users/{username}/repos"

    try:
        profile_response = requests.get(profile_url, headers=HEADERS, timeout=15)
        repos_response = requests.get(repo_url, headers=HEADERS, timeout=15)
    except requests.RequestException as error:
        raise RuntimeError(f"Failed to reach GitHub API: {error}") from error

    if profile_response.status_code != 200:
        raise RuntimeError(
            f"GitHub profile request failed with status {profile_response.status_code}"
        )

    if repos_response.status_code != 200:
        raise RuntimeError(
            f"GitHub repos request failed with status {repos_response.status_code}"
        )

    profile = profile_response.json()
    repos = repos_response.json()

    if not isinstance(profile, dict):
        raise RuntimeError("GitHub profile response was not valid JSON.")

    if not isinstance(repos, list):
        raise RuntimeError("GitHub repos response was not valid JSON.")

    return {
        "profile": profile,
        "repos": repos,
    }