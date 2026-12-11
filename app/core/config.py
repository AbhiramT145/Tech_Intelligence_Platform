from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    # PostgreSQL

    DB_HOST: str
    DB_PORT: int
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str


    # GitHub API

    GITHUB_TOKEN: str

    GITHUB_SEARCH_QUERY: str = "machine learning"

    GITHUB_SORT: str = "stars"

    GITHUB_ORDER: str = "desc"

    GITHUB_PER_PAGE: int = 100

    GITHUB_MAX_PAGES: int = 2


    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()