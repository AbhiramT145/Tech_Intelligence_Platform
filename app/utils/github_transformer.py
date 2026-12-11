def transform_repositories(data, search_keyword):
    repositories = []

    for repo in data.get("items", []):

        repositories.append(
            {
                "github_repo_id": repo["id"],
                "repository_name": repo["name"],
                "owner": repo["owner"]["login"],
                "description": repo["description"],
                "language": repo["language"],
                "stars": repo["stargazers_count"],
                "forks": repo["forks_count"],
                "open_issues": repo["open_issues_count"],
                "repository_url": repo["html_url"],
                "searched_keyword": search_keyword,
                "created_at": repo["created_at"],
                "updated_at": repo["updated_at"],
            }
        )

    return repositories