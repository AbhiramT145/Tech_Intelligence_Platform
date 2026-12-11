import requests
import psycopg2


def extract_and_load_github():

    print("Starting GitHub ETL...")


    # Extract
    url = "https://api.github.com/search/repositories"

    params = {
        "q": "machine learning",
        "sort": "stars",
        "order": "desc",
        "per_page": 5
    }


    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    repositories = response.json()["items"]


    print(f"Extracted {len(repositories)} repositories")


    # Load
    connection = psycopg2.connect(
        host="postgres",
        database="ai_platform_db",
        user="postgres",
        password="1289"
    )

    cursor = connection.cursor()


    for repo in repositories:

        cursor.execute(
            """
            INSERT INTO github_repositories
            (
                github_id,
                name,
                full_name,
                owner,
                stars,
                forks,
                language,
                html_url
            )
            VALUES
            (%s,%s,%s,%s,%s,%s,%s,%s)

            ON CONFLICT (github_id)
            DO NOTHING;
            """,
            (
                repo["id"],
                repo["name"],
                repo["full_name"],
                repo["owner"]["login"],
                repo["stargazers_count"],
                repo["forks_count"],
                repo["language"],
                repo["html_url"]
            )
        )


    connection.commit()

    cursor.close()
    connection.close()


    print("GitHub ETL completed successfully!")