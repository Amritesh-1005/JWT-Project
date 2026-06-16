# JWT Project

A FastAPI-based REST API that implements JWT Authentication and Supabase integration.

## Features

- User Registration
- User Login
- JWT Token Generation
- Protected Routes
- Task Management
- Category Management
- Supabase Database Integration

## Tech Stack

- Python
- FastAPI
- JWT (JSON Web Tokens)
- Supabase
- Pydantic
- Uvicorn

## Installation

Clone the repository:

```bash
git clone https://github.com/Amritesh-1005/JWT-Project.git
cd JWT-Project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
JWT_SECRET_KEY=your_secret_key
```

Run the application:

```bash
uvicorn main:app --reload
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|----------|------------|-------------|
| POST | /register | Register a new user |
| POST | /login | Login and receive JWT token |

### Categories

| Method | Endpoint |
|----------|------------|
| POST | /categories |
| GET | /get_categories |

### Tasks

| Method | Endpoint |
|----------|------------|
| POST | /task |

## Authentication

Protected endpoints require a JWT token:

```http
Authorization: Bearer <your_token>
```

## Author

Amritesh
