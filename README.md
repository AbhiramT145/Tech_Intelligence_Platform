# AI Tech Intelligence Platform

An end-to-end data platform that collects GitHub repository intelligence through automated ETL workflows, stores processed data in PostgreSQL, and exposes the information through a FastAPI backend.

This project demonstrates backend development, data engineering, API integration, database management, workflow orchestration, and containerized application deployment.

---

# Project Overview

The AI Tech Intelligence Platform automates the process of collecting and managing technology ecosystem data.

Apache Airflow is used to orchestrate ETL pipelines that extract repository information from the GitHub API, transform the data into structured records, and load it into PostgreSQL.

FastAPI provides REST APIs to access the stored information.

---

# Architecture

```
                         GitHub API
                             |
                             |
                             ▼
                    Apache Airflow DAG
                             |
                             |
                    Extract Repository Data
                             |
                             |
                             ▼
                      Transform Data
                             |
                             |
                             ▼
                    PostgreSQL Database
                             |
                             |
                             ▼
                     FastAPI Backend
                             |
                             |
                             ▼
                    API Endpoints
```

---

# Features

## Automated ETL Pipeline

- Automated data extraction using Apache Airflow
- GitHub REST API integration
- Repository data processing and transformation
- Data loading into PostgreSQL
- Duplicate prevention during database insertion

---

## Backend API

- FastAPI REST API implementation
- SQLAlchemy ORM integration
- PostgreSQL database connectivity
- Automatic Swagger API documentation

---

## Database Management

The platform stores:

- User information
- Repository information
- Search history
- GitHub repository analytics data

---

## Containerized Environment

The complete application runs using Docker:

- FastAPI container
- PostgreSQL container
- Airflow Webserver container
- Airflow Scheduler container

Docker Compose manages the complete environment.

---

# Tech Stack

## Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic

## Data Engineering

- Apache Airflow
- ETL Pipelines
- REST API Data Extraction
- Data Transformation

## Database

- PostgreSQL

## DevOps

- Docker
- Docker Compose
- Environment Variables

## External APIs

- GitHub REST API

---

# Project Structure

```
AI_Tech_Platform/

│
├── app/
│   ├── api/
│   │   ├── users.py
│   │   ├── repository.py
│   │   ├── analytics.py
│   │   ├── dashboard.py
│   │   └── search.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── repository.py
│   │   ├── search_history.py
│   │   └── github_repository.py
│   │
│   └── main.py
│
├── airflow/
│   └── dags/
│       ├── github_etl.py
│       └── github_tasks.py
│
├── screenshots/
│   ├── airflow_success.png
│   └── fastapi_docs.png
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
└── README.md
```

---

# How It Works

## 1. Data Extraction

The Airflow ETL pipeline connects to the GitHub API and collects repository information.

Collected information includes:

- Repository name
- Repository owner
- Stars
- Forks
- Programming language
- Repository URL

---

## 2. Data Transformation

The extracted API response is transformed into structured records suitable for database storage.

---

## 3. Data Loading

Processed repository information is stored in PostgreSQL.

Example table:

```
github_repositories

- github_id
- name
- full_name
- owner
- stars
- forks
- language
- html_url
```

---

## 4. API Access

FastAPI exposes the stored data through REST endpoints.

API documentation:

```
http://localhost:8000/docs
```

---

# Screenshots

## Airflow ETL Pipeline

The GitHub ETL workflow is successfully executed and monitored using Apache Airflow.

![Airflow ETL Success](C:\Users\abhir\OneDrive\Documents\AI_Tech_Platform\AI_Tech_Platform\airflow_success.png)


---

## FastAPI Swagger Documentation

FastAPI automatically generates interactive API documentation using Swagger UI.

![FastAPI Swagger Documentation](C:\Users\abhir\OneDrive\Documents\AI_Tech_Platform\AI_Tech_Platform\fastapi_docs.png)

---

# Running the Project

## Prerequisites

Install:

- Docker Desktop
- Git

---

## Clone Repository

```bash
git clone https://github.com/AbhiramT145/AI_Tech_Platform.git

cd AI_Tech_Platform
```

---

## Environment Configuration

Create a `.env` file:

```
DB_HOST=postgres
DB_PORT=5432
DB_NAME=ai_platform_db
DB_USER=postgres
DB_PASSWORD=your_password
```

---

## Start Application

Run:

```bash
docker compose up --build
```

---

# Access Services

## FastAPI

Application:

```
http://localhost:8000
```

Swagger Documentation:

```
http://localhost:8000/docs
```

---

## Airflow

```
http://localhost:8080
```

Airflow is used to monitor and execute ETL workflows.

---

## PostgreSQL

Database:

```
ai_platform_db
```

---

# API Endpoints

## Search

```
GET /api/v1/search/repositories
```

Search repositories through the backend API.

---

## Users

```
POST /api/v1/users/register
```

Register application users.

---

## Dashboard

```
GET /
```

Dashboard information endpoint.

---

## Analytics

```
GET /api/v1/analytics/dashboard
```

Provides analytics information.

---

## Repository

```
GET /repository/{repository_id}
```

Retrieve repository details.

---

# Database Tables

## users

Stores user information.

---

## repositories

Stores repository records.

---

## search_history

Stores search activity information.

---

## github_repositories

Stores GitHub repository data collected through the automated ETL pipeline.

---

# Skills Demonstrated

This project demonstrates practical experience with:

- Backend API development
- REST API integration
- Database design
- SQLAlchemy ORM
- ETL pipeline development
- Apache Airflow workflow orchestration
- PostgreSQL
- Docker containerization
- Multi-service application architecture

---

# Author

**Abhiram Bharadwaj**

GitHub:

https://github.com/AbhiramT145