import os
import requests
import psycopg2

from dotenv import load_dotenv

load_dotenv()


def extract_data():
    """
    Extract repository data from the GitHub REST API.
    Supports multiple search queries and pagination.
    """

    print("========== EXTRACT STAGE ==========")

    url = "https://api.github.com/search/repositories"


    github_token = os.getenv("GITHUB_TOKEN")

    headers = {}

    if github_token and github_token != "test":
        headers["Authorization"] = f"Bearer {github_token}"


    search_queries = os.getenv(
        "GITHUB_SEARCH_QUERIES",
        "machine learning"
    ).split(",")


    sort = os.getenv(
        "GITHUB_SORT",
        "stars"
    )


    order = os.getenv(
        "GITHUB_ORDER",
        "desc"
    )


    per_page = int(
        os.getenv(
            "GITHUB_PER_PAGE",
            100
        )
    )


    max_pages = int(
        os.getenv(
            "GITHUB_MAX_PAGES",
            1
        )
    )


    repositories = []


    for query in search_queries:

        query = query.strip()

        print(
            f"\nSearching repositories for: {query}"
        )


        for page in range(1, max_pages + 1):

            print(
                f"Fetching page {page}..."
            )


            params = {
                "q": query,
                "sort": sort,
                "order": order,
                "per_page": per_page,
                "page": page
            }


            response = requests.get(
                url=url,
                params=params,
                headers=headers,
                timeout=30
            )


            response.raise_for_status()


            page_data = response.json().get(
                "items",
                []
            )


            print(
                f"{query} | Page {page}: {len(page_data)} repositories"
            )


            repositories.extend(page_data)


            if len(page_data) < per_page:
                break



    print(
        f"\nTotal repositories extracted before cleaning: {len(repositories)}"
    )


    # Remove duplicate repositories
    unique_repositories = {
        repo["id"]: repo
        for repo in repositories
    }


    repositories = list(
        unique_repositories.values()
    )


    print(
        f"Unique repositories extracted: {len(repositories)}"
    )


    return repositories





def transform_data(repositories):
    """
    Validate and transform raw GitHub API data.
    """

    print("========== TRANSFORM STAGE ==========")


    transformed_data = []

    skipped_records = 0


    for repo in repositories:


        if (
            not repo.get("id")
            or not repo.get("name")
            or not repo.get("owner")
        ):
            skipped_records += 1
            continue



        stars = int(
            repo.get(
                "stargazers_count",
                0
            )
        )


        forks = int(
            repo.get(
                "forks_count",
                0
            )
        )


        if forks == 0:

            star_fork_ratio = float(stars)

        else:

            star_fork_ratio = round(
                stars / forks,
                2
            )



        transformed_repo = {

            "github_id": repo["id"],

            "name": repo["name"].strip(),

            "full_name": repo["full_name"].strip(),

            "owner": repo["owner"]["login"].strip(),

            "stars": stars,

            "forks": forks,

            "language": repo.get(
                "language"
            ) or "Unknown",

            "html_url": repo["html_url"],

            "star_fork_ratio": star_fork_ratio
        }


        transformed_data.append(
            transformed_repo
        )



    print(
        f"Valid repositories   : {len(transformed_data)}"
    )


    print(
        f"Skipped repositories : {skipped_records}"
    )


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



    print(
        f"Inserted repositories : {inserted}"
    )


    print(
        "Load completed successfully."
    )





def extract_and_load_github():

    print(
        "\n========== GITHUB ETL PIPELINE STARTED ==========\n"
    )


    repositories = extract_data()


    transformed_data = transform_data(
        repositories
    )


    load_data(
        transformed_data
    )


    print(
        "\n========== GITHUB ETL PIPELINE COMPLETED ==========\n"
    )