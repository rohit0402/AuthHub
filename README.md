[![CI Status](https://github.com/rohit0402/AuthHub/actions/workflows/ci.yml/badge.svg)](https://github.com/rohit/auth-service/actions)

# 🔐 AuthHub

A production-style authentication and user management backend built with **FastAPI**, **PostgreSQL**, **Redis**, **Celery**, **Docker**, and **GitHub Actions**.

AuthHub provides secure JWT authentication, refresh token management, email verification, password reset, Redis-based login rate limiting, asynchronous email delivery, automated testing, and a CI-ready development workflow.

> This project was built to learn production backend development, scalable architecture, and modern backend engineering practices.

---

## 🚀 Features

- 🔑 JWT Authentication
- 🔄 Refresh Token Authentication
- 📧 Email Verification
- 🔒 Forgot & Reset Password
- 👤 User Profile Management
- 🚦 Redis Login Rate Limiting
- ⚡ Celery Background Tasks
- 📨 SMTP Email Integration
- 🐘 PostgreSQL Database
- 🧱 SQLAlchemy ORM
- 🔄 Alembic Database Migrations
- 🐳 Docker & Docker Compose
- 🧪 Automated Testing with Pytest
- ⚙️ GitHub Actions CI
- 📜 Structured Logging

## 🏗 System Architecture

```mermaid
graph TD

A[Client / Frontend]

A --> B[FastAPI Backend]

B --> C[Authentication Service]
B --> D[User Service]

C --> E[(PostgreSQL)]

D --> E

C --> F[(Redis)]

F --> G[Celery Worker]

G --> H[SMTP Server]

B --> I[JWT Authentication]

I --> A
```


## 📁 Project Structure

```
auth-service/
│
├── app/
│   ├── core/           # Configuration, JWT, Redis, Logging
│   ├── database/       # Database connection & dependencies
│   ├── models/         # SQLAlchemy ORM models
│   ├── routers/        # API endpoints
│   ├── schemas/        # Pydantic request & response models
│   ├── services/       # Business logic
│   ├── tasks/          # Celery background tasks
│   ├── utils/          # Helper utilities
│   └── main.py
│
├── alembic/            # Database migrations
├── tests/              # Unit & API tests
├── .github/            # GitHub Actions workflow
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 📂 Folder Responsibilities

| Folder | Responsibility |
|---------|----------------|
| **core/** | Application configuration, JWT utilities, Redis client, logging setup |
| **database/** | SQLAlchemy engine, session management, dependency injection |
| **models/** | Database tables defined using SQLAlchemy ORM |
| **schemas/** | Request and response validation using Pydantic |
| **routers/** | FastAPI route definitions and API endpoints |
| **services/** | Business logic separated from API routes |
| **tasks/** | Celery background tasks (email sending) |
| **utils/** | Helper functions such as rate limiting |
| **tests/** | Unit tests and API integration tests |


## 🔐 Authentication Flow

```mermaid
graph TD

A[User Signup]

A --> B[Password Hashing]

B --> C[Store User in PostgreSQL]

C --> D[Generate Verification Token]

D --> E[Send Email using Celery]

E --> F[User Verifies Email]

F --> G[Login]

G --> H[Generate Access Token]

G --> I[Generate Refresh Token]

H --> J[Protected API]

J --> K{Access Token Expired?}

K -->|Yes| L[Use Refresh Token]

L --> M[Generate New Access Token]

M --> J
```

## 🗄 Database Schema

### Users

| Column | Type | Description |
|---------|------|-------------|
| id | Integer | Primary Key |
| username | String | Unique username |
| email | String | Unique email address |
| password | String | Hashed password (bcrypt) |
| phone | String | User phone number |
| role | String | User role (user/admin) |
| is_active | Boolean | Email verification status |

---

### Refresh Tokens

| Column | Type | Description |
|---------|------|-------------|
| id | Integer | Primary Key |
| refresh_token | String | JWT Refresh Token |
| user_id | Integer | Foreign Key → Users |
| is_revoked | Boolean | Token revocation status |
| expires_at | DateTime | Token expiration time |

---

## 📊 Entity Relationship Diagram

```mermaid
erDiagram

USERS ||--o{ REFRESH_TOKENS : owns

USERS {
    int id PK
    string username
    string email
    string password
    boolean is_active
    string role
}

REFRESH_TOKENS {
    int id PK
    string refresh_token
    boolean is_revoked
    datetime expires_at
    int user_id FK
}
```

## 📡 API Endpoints

### Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/users/signup` | Register a new user |
| GET | `/users/verify-email` | Verify email |
| POST | `/users/login` | Login user |
| POST | `/users/refresh-token` | Generate new access token |

---

### User

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/users/profile` | Get current profile |
| PUT | `/users/update-profile` | Update profile |
| PUT | `/users/change-password` | Change password |

---

### Password Recovery

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/users/forgot-password` | Send reset email |
| PUT | `/users/reset-password` | Reset password |

## 🚀 Getting Started

### Clone Repository

```bash
git clone https://github.com/<your-username>/auth-service.git

cd auth-service
```

### Create Environment Variables

Create a `.env` file.

```env
DATABASE_URL=
SECRET_KEY=
ALGORITHM=
SMTP_HOST=
SMTP_PORT=
SMTP_EMAIL=
SMTP_PASSWORD=
BASE_URL=
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Database Migrations

```bash
alembic upgrade head
```

### Start Server

```bash
uvicorn app.main:app --reload
```

## 🐳 Docker

Run the complete application using Docker Compose.

```bash
docker compose up --build
```

This starts:

- FastAPI
- PostgreSQL
- Redis
- Celery Worker

## 🧪 Testing

Run all tests:

```bash
pytest
```

Current test status:

```text
20 passed
```

The project includes:

- Unit Tests
- API Tests
- JWT Tests
- Redis Tests
- Authentication Tests


## ⚙️ Continuous Integration

GitHub Actions automatically executes:

- Install Dependencies
- Run Pytest
- Validate every Push & Pull Request

Every commit is automatically tested before merging.


## 🔮 Future Improvements

- OAuth2 Login (Google/GitHub)
- Role-Based Access Control (RBAC)
- Multi-Factor Authentication (MFA)
- Email Templates
- Prometheus & Grafana Monitoring
- Kubernetes Deployment
- API Versioning
- Refresh Token Rotation


## 📚 What I Learned

Building AuthHub helped me understand:

- Designing layered backend architecture
- JWT authentication and refresh token workflows
- SQLAlchemy ORM and Alembic migrations
- Redis caching and login rate limiting
- Celery asynchronous task processing
- Docker containerization
- Automated testing with Pytest
- Continuous Integration using GitHub Actions

## 👨‍💻 Author

**Rohit Sonar**

Backend Developer | FastAPI | Python | PostgreSQL | Docker | Redis | AI/LLMs


![CI](https://github.com/<rohit0402>/<AuthHub>/actions/workflows/ci.yml/badge.svg)
