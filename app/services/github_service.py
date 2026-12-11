import requests


BASE_URL = "https://api.github.com/search/repositories"


def search_github_repositories(query: str):
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()