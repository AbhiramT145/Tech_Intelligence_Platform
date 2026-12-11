import os
import requests
import psycopg2

from dotenv import load_dotenv

load_dotenv()


def extract_data():
    """
    Extract repository data from the GitHub REST API.
    """

    print("========== EXTRACT STAGE ==========")

    url = "https://api.github.com/search/repositories"

    params = {
        "q": "machine learning",
        "sort": "stars",
        "order": "desc",
        "per_page": 5
    }

    headers = {}

    github_token = os.getenv("GITHUB_TOKEN")

    if github_token and github_token != "test":
        headers["Authorization"] = f"Bearer {github_token}"

    response = requests.get(
        url=url,
        params=params,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    repositories = response.json()["items"]

    print(f"Extracted {len(repositories)} repositories")

    return repositories


def transform_data(repositories):
    """
    Validate and transform raw GitHub API data.
    """

    print("========== TRANSFORM STAGE ==========")

    transformed_data = []

    skipped_records = 0

    for repo in repositories:

        # Validate required fields
        if (
            not repo.get("id")
            or not repo.get("name")
            or not repo.get("owner")
        ):
            skipped_records += 1
            continue

        stars = int(repo.get("stargazers_count", 0))
        forks = int(repo.get("forks_count", 0))

        if forks == 0:
            star_fork_ratio = float(stars)
        else:
            star_fork_ratio = round(stars / forks, 2)

        transformed_repo = {
            "github_id": repo["id"],
            "name": repo["name"].strip(),
            "full_name": repo["full_name"].strip(),
            "owner": repo["owner"]["login"].strip(),
            "stars": stars,
            "forks": forks,
            "language": repo.get("language") or "Unknown",
            "html_url": repo["html_url"],
            "star_fork_ratio": star_fork_ratio
        }

        transformed_data.append(transformed_repo)

    print(f"Valid repositories   : {len(transformed_data)}")
    print(f"Skipped repositories : {skipped_records}")

    return transformed_data


def load_data(transformed_data):
    """
    Load transformed data into PostgreSQL.
    """

    print("========== LOAD STAGE ==========")

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cursor = connection.cursor()

    inserted = 0

    for repo in transformed_data:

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
                html_url,
                star_fork_ratio
            )
            VALUES
            (%s,%s,%s,%s,%s,%s,%s,%s,%s)

            ON CONFLICT (github_id)
            DO NOTHING;
            """,
            (
                repo["github_id"],
                repo["name"],
                repo["full_name"],
                repo["owner"],
                repo["stars"],
                repo["forks"],
                repo["language"],
                repo["html_url"],
                repo["star_fork_ratio"]
            )
        )

        if cursor.rowcount == 1:
            inserted += 1

    connection.commit()

    cursor.close()
    connection.close()

    print(f"Inserted repositories : {inserted}")
    print("Load completed successfully.")


def extract_and_load_github():

    print("\n========== GITHUB ETL PIPELINE STARTED ==========\n")

    repositories = extract_data()

    transformed_data = transform_data(repositories)

    load_data(transformed_data)

    print("\n========== GITHUB ETL PIPELINE COMPLETED ==========\n")