# Backend

FastAPI backend scaffold for the AI-Powered Knowledge Quiz Builder.

Creating virtual Environment 
python -m venv myenv --> (Only once)
myenv\Scripts\activate

Command to start Server 
uvicorn app.main:app --reload

## Folder Responsibilities

- `app/routers` - HTTP route definitions.
- `app/schemas` - Pydantic request and response schemas.
- `app/models` - Domain and database-facing models.
- `app/repositories` - MongoDB data access layer.
- `app/services` - Business logic and external service orchestration.
- `app/core` - Configuration, settings, security, and logging.
- `app/db` - MongoDB connection and indexes.
- `app/middleware` - Cross-cutting request middleware.
- `app/dependencies` - FastAPI dependency injection helpers.
- `app/utils` - Generic reusable utilities.
- `app/exceptions` - Custom application exception types.
- `app/constants` - Shared constants and messages.
- `tests` - Backend tests by layer.
