# FastAPI Backend Development

A structured, project-based study of backend API development with [FastAPI](https://fastapi.tiangolo.com) and Python. The repository holds the code I write while working toward production-grade REST APIs.

## Goal

Build the skills to design, implement, test and deploy a secure, database-backed REST API with FastAPI, and demonstrate them in a deployed capstone project.

## Scope

| Area | What I am working on |
|---|---|
| **API fundamentals** | Routing, path and query parameters, request and response models, status codes, error handling |
| **Data validation** | Pydantic v2 models, custom validators, typed request and response schemas |
| **Application design** | Dependency injection, routers and modular project structure, middleware, CORS, background tasks |
| **Persistence** | SQL, SQLAlchemy, Alembic migrations, SQLite and PostgreSQL |
| **Security** | Password hashing, OAuth2 with JWT, role-based access control |
| **Quality** | Automated tests with pytest, linting and formatting with Ruff, static typing with mypy |
| **Delivery** | Docker and Docker Compose, environment-based configuration, CI/CD with GitHub Actions, cloud deployment |

## Planned projects

Each project builds on the previous one.

1. **To-do API.** Full CRUD with in-memory storage, covering the core framework.
2. **Blog API.** Users, posts and comments backed by a relational database.
3. **Authenticated notes service.** JWT login, with each user able to access only their own data.
4. **URL shortener.** Redis caching and basic performance considerations.
5. **Capstone.** A containerised, tested and deployed API with authentication, roles and a CI/CD pipeline.

## Tech stack

Python, FastAPI, Pydantic, SQLAlchemy, Alembic, PostgreSQL, Redis, pytest, Docker, GitHub Actions

## Approach

- Follow the official FastAPI documentation first, then extend it with independent projects.
- Keep each project in its own directory with its own dependencies and documentation.
- Write tests alongside features, and keep configuration and secrets out of source control.

## Status

In progress. Project status will be updated here as each one is completed.

## Background

Prior experience in C++. This repository documents the transition to Python and web backend development.
