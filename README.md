# Local AI Platform

A research project in collaboration with Professor Abdoli exploring locally hosted AI systems for educational environments.

## Objective

Develop a proof of concept that allows users to interact with a locally hosted LLM through a web interface while storing conversation data in a local database, without relying on external cloud services.

## Technology Stack

| Technology | Purpose |
|---|---|
| Svelte + Vite | Lightweight frontend interface |
| FastAPI | Python backend and REST API |
| SQLite | Local conversation storage |
| sqlite3 | Native Python database access |
| Ollama | Local LLM inference |
| Pydantic | Data validation |
| Git | Version control |

## Prototype Features

- Create, view and resume conversations.
- Support stateful, multi-turn interactions.
- Provide entire conversation history as context, within model limits.
- Generate non-streaming AI responses.
- Store messages and timestamps locally.
- Operate offline after initial setup.
- Support single-user operation.

## System Architecture

The platform follows a client-server architecture with a modular monolithic backend, prioritizing simplicity, separation of concerns, maintainability, and rapid prototyping.

| Component | Responsibility |
|---|---|
| Frontend | User interactions and conversation display |
| Backend | Application logic and coordination |
| Database | Persistent conversation and message storage |
| LLM Engine | Local AI inference |

### Message Lifecycle

1. The user submits a message through the frontend.
2. FastAPI receives and validates the request.
3. The backend stores the user message in SQLite.
4. The backend retrieves the conversation history.
5. Ollama receives the conversation history and generates a response.
6. The backend stores the AI-generated response in SQLite.
7. The complete response is returned to the frontend.

## Database Design

The database consists of two tables with a one-to-many relationship between conversations and messages.

### Conversations

| Column | Type | Constraint |
|---|---|---|
| id | INTEGER | Primary Key |
| title | TEXT | |
| created_at | DATETIME | |
| updated_at | DATETIME | |

### Messages

| Column | Type | Constraint |
|---|---|---|
| id | INTEGER | Primary Key |
| conversation_id | INTEGER | Foreign Key |
| role | TEXT | user, assistant, or system |
| content | TEXT | |
| created_at | DATETIME | |

Database operations will be isolated within a dedicated repository layer using Python's native sqlite3 library.

## API Design

The backend uses a REST API with HTTP and JSON communication.

| Method | Endpoint | Description |
|---|---|---|
| POST | /conversations | Create a conversation |
| GET | /conversations | List previous conversations |
| GET | /conversations/{id} | Retrieve conversation and messages |
| POST | /conversations/{id}/messages | Send a message and receive an AI response |

## Project Structure

The project follows a monorepo structure containing both frontend and backend applications.

```text
.
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── stores/
│   │   └── App.svelte
│   └── package.json
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   ├── database.py
│   │   └── main.py
│   ├── tests/
│   └── requirements.txt
├── data/
├── .gitignore
└── README.md
```

## Architectural Decisions

| Decision | Rationale |
|---|---|
| Modular monolith | Reduce architectural complexity while maintaining separation of concerns |
| SQLite | Lightweight, local data persistence |
| Native sqlite3 | Minimize dependencies and accelerate prototyping |
| Repository layer | Decouple database operations from application logic |
| REST API | Standardized and straightforward communication |
| Non-streaming responses | Reduce initial implementation complexity |
| Monorepo | Simplify development and version control |
| Backend-first development | Validate core functionality before frontend integration |
| No Docker initially | Minimize environment configuration complexity |

The project is currently transitioning from system design to backend implementation. Technology choices are subject to change as research requirements evolve.
