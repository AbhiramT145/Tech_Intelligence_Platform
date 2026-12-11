# Tech Intelligence Platform

[![Python Tests](https://github.com/AbhiramT145/Tech_Intelligence_Platform/actions/workflows/python-tests.yml/badge.svg)](https://github.com/AbhiramT145/Tech_Intelligence_Platform/actions/workflows/python-tests.yml)
![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi)
![Apache Airflow](https://img.shields.io/badge/Airflow-017CEE?logo=apacheairflow)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker)

An end-to-end data engineering platform that collects open-source technology data from GitHub, processes it with an Apache Airflow ETL pipeline, stores it in PostgreSQL, and serves it through a FastAPI REST API. The whole stack runs with Docker Compose and is tested with Pytest and GitHub Actions.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [ETL Pipeline](#etl-pipeline)
- [Pipeline Configuration](#pipeline-configuration)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)
- [Analytics Queries](#analytics-queries)
- [Testing and CI](#testing-and-ci)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Overview

Tech Intelligence Platform is a production-style data pipeline that combines API ingestion, workflow automation, data transformation, database management, backend API development, and containerized deployment.

It collects GitHub repository metadata across several technology domains:

- Artificial Intelligence and Machine Learning
- Data Engineering
- Backend Development
- Databases
- Developer Tools
- Cloud and DevOps

The raw API responses are converted into structured, analytics-ready records that can be queried through the API.

---

## Features

**Data collection**
- Multi-category repository search through the GitHub REST API
- Pagination support and configurable search keywords
- GitHub token authentication
- Duplicate repository removal

**ETL pipeline (Apache Airflow)**
- Extract, transform, and load tasks with validation, cleaning, and feature engineering
- Idempotent loading using PostgreSQL `ON CONFLICT`
- Scheduling, monitoring, and execution logs through the Airflow UI

**Backend API (FastAPI)**
- REST endpoints for repositories, search, analytics, and users
- Pydantic validation and SQLAlchemy ORM
- Health check and interactive Swagger documentation

**DevOps**
- Four-service Docker Compose setup
- Secrets kept in environment variables and excluded from Git
- Pytest test suite with GitHub Actions continuous integration

---

## Architecture

```text
GitHub REST API
       │
       ▼
Apache Airflow DAG
  ├── Extract    (multi-query search with pagination)
  ├── Transform  (validate, clean, feature engineering)
  └── Load       (insert into PostgreSQL, skip duplicates)
       │
       ▼
PostgreSQL
       │
       ▼
FastAPI REST API
       │
       ▼
Search · Analytics · Swagger UI
```

---

## ETL Pipeline

The Airflow DAG runs three tasks in order.

### 1. Extract
- Connects to the GitHub REST API with token authentication
- Runs multiple technology searches (for example: machine learning, data engineering, fastapi, docker, postgresql, artificial intelligence)
- Handles pagination and collects repository metadata
- Returns the raw repository data

### 2. Transform
- Validates required repository fields
- Removes duplicate repositories
- Handles missing values, such as a missing language
- Converts data types
- Generates the derived metric `star_fork_ratio`

Example:

```text
Input:   { "name": "tensorflow", "stars": 180000, "forks": 70000 }
Process: star_fork_ratio = 180000 / 70000 = 2.57
Output:  { "name": "tensorflow", "star_fork_ratio": 2.57 }
```

### 3. Load
- Opens a database connection and inserts the processed records
- Skips records that already exist, so reruns do not create duplicates

```sql
ON CONFLICT (github_id) DO NOTHING;
```

---

## Pipeline Configuration

Search behavior is controlled through environment variables, so the pipeline can be tuned without changing code.

| Variable | Purpose | Default in `.env.example` |
|---|---|---|
| `GITHUB_TOKEN` | GitHub personal access token | your token |
| `GITHUB_SORT` | Sort field for search results | `stars` |
| `GITHUB_ORDER` | Sort order | `desc` |
| `GITHUB_PER_PAGE` | Results per page | `100` |
| `GITHUB_MAX_PAGES` | Pages fetched per search query | `2` |

With 6 search queries, 2 pages per query, and 100 results per page, a run can fetch up to 1,200 repositories before duplicates are removed.

---

## Tech Stack

| Area | Technologies |
|---|---|
| Language | Python 3.12+ |
| Orchestration | Apache Airflow |
| Data processing | Pandas |
| Database | PostgreSQL |
| Backend | FastAPI, SQLAlchemy, Pydantic, Uvicorn |
| DevOps | Docker, Docker Compose, GitHub Actions |
| Testing | Pytest |
| External API | GitHub REST API |

---

## Project Structure

```text
Tech_Intelligence_Platform/
├── app/
│   ├── api/            # route handlers (analytics, github, repository, search, users)
│   ├── core/           # configuration
│   ├── database/       # database connection and sessions
│   ├── models/         # SQLAlchemy models
│   ├── schemas/        # Pydantic schemas
│   ├── services/       # business logic
│   └── main.py
├── airflow/
│   └── dags/           # ETL DAG and task functions
├── tests/
├── screenshots/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── .env.example
└── README.md
```

---

## Getting Started

### Prerequisites
- Docker Desktop (includes Docker Compose)
- Git
- A GitHub personal access token

### 1. Clone the repository

```bash
git clone https://github.com/AbhiramT145/Tech_Intelligence_Platform.git
cd Tech_Intelligence_Platform
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Then edit `.env`:

```env
DB_HOST=postgres
DB_PORT=5432
DB_NAME=ai_platform_db
DB_USER=postgres
DB_PASSWORD=your_password

GITHUB_TOKEN=your_github_personal_access_token
GITHUB_SORT=stars
GITHUB_ORDER=desc
GITHUB_PER_PAGE=100
GITHUB_MAX_PAGES=2
```

The `.env` file is ignored by Git. Never commit your token or database password.

### 3. Build and start the platform

```bash
docker compose up --build
```

Check that all four containers are running:

```bash
docker ps
```

Expected containers: `ai_platform_api`, `ai_platform_postgres`, `airflow_webserver`, `airflow_scheduler`.

### 4. Open the services

| Service | URL |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| Airflow | http://localhost:8080 |

### 5. Run the ETL pipeline

1. Open Airflow at http://localhost:8080 and sign in (local development login: `admin` / `admin`).
2. Enable the GitHub ETL DAG.
3. Click **Trigger DAG** and wait for the run to turn green.
4. Open http://localhost:8000/docs to query the loaded data.

If the Airflow user does not exist, create it:

```bash
docker exec -it airflow_webserver airflow users create \
  --username admin --firstname Abhiram --lastname Bharadwaj \
  --role Admin --email admin@example.com --password admin
```

### 6. Verify the data in PostgreSQL

```bash
docker exec -it ai_platform_postgres psql -U postgres -d ai_platform_db
```

```sql
SELECT COUNT(*) FROM github_repositories;
```

To stop everything: `docker compose down`

---

## API Endpoints

Interactive documentation: http://localhost:8000/docs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| GET | `/api/v1/repository` | List stored repositories |
| GET | `/api/v1/repository/{repository_id}` | Get one repository |
| GET | `/api/v1/github/repositories` | Fetch repositories from GitHub |
| GET | `/api/v1/search/repositories` | Search stored repositories |
| GET | `/api/v1/analytics/dashboard` | Dashboard statistics |
| POST | `/api/v1/users/register` | Register a user |

Example responses:

```json
GET /
{ "message": "Tech Intelligence Platform API" }

GET /health
{ "status": "healthy" }
```

The analytics endpoint returns total repositories, total stars, number of languages, the most starred repository, the top repositories, and the programming language distribution. All of it is computed in PostgreSQL with SQLAlchemy aggregation.

---

## Database Schema

Database: `ai_platform_db`

| Table | Purpose |
|---|---|
| `github_repositories` | Repository data loaded by the ETL pipeline |
| `repositories` | Repository records used by the application |
| `users` | Application users |
| `search_history` | Search activity |

### github_repositories

| Column | Type | Description |
|---|---|---|
| `github_id` | BIGINT | Unique GitHub repository ID (conflict key) |
| `name` | TEXT | Repository name |
| `full_name` | TEXT | Owner and repository name |
| `owner` | TEXT | GitHub owner username |
| `stars` | INTEGER | Star count |
| `forks` | INTEGER | Fork count |
| `language` | TEXT | Primary programming language |
| `html_url` | TEXT | Repository URL |
| `star_fork_ratio` | FLOAT | Stars divided by forks |

---

## Analytics Queries

Programming language distribution:

```sql
SELECT language, COUNT(*) AS repositories
FROM github_repositories
GROUP BY language
ORDER BY repositories DESC;
```

Most popular repositories:

```sql
SELECT name, stars, forks, star_fork_ratio
FROM github_repositories
ORDER BY stars DESC
LIMIT 10;
```

---

## Testing and CI

Run the tests locally:

```bash
pytest
```

Every push to `main` triggers a GitHub Actions workflow that checks out the code, installs dependencies, sets environment variables, and runs Pytest. The build status badge is at the top of this README.

---

## Screenshots

### Airflow ETL pipeline
![Airflow DAG Success](screenshots/airflow_success.png)

### FastAPI Swagger documentation
![FastAPI Documentation](screenshots/fastapi_docs.png)

---

## Future Enhancements

The current platform is a data engineering foundation, and the collected dataset can support further features:

- Semantic repository search using TF-IDF or sentence embeddings
- Repository similarity and technology recommendation
- Trend analysis over time with incremental ETL runs
- Interactive analytics dashboard with charts
- More unit and integration tests
- JWT authentication and API rate limiting
- Cloud deployment (AWS, Azure, or GCP)

---

## Author

**Abhiram Bharadwaj**
B.Tech in Bioinformatics, Minor in Artificial Intelligence and Machine Learning

GitHub: [AbhiramT145](https://github.com/AbhiramT145)

Interests: Data Engineering, Machine Learning, Backend Development, AI-powered applications