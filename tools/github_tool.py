import requests
from typing import Optional, Dict


def get_github_stats(repo_full_name: str) -> Dict:
    """
    Fetches stars, forks, and description for a GitHub repository.
    Args:
        repo_full_name: Format 'owner/repo' (e.g., 'langchain-ai/langchain')
    """
    url = f"https://api.github.com/repos/{repo_full_name}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return {
            "repo": data.get("full_name"),
            "stars": data.get("stargazers_count"),
            "forks": data.get("forks_count"),
            "description": data.get("description"),
            "error": None
        }
    else:
        return {"error": f"Failed to fetch data: {response.status_code}", "details": response.text}