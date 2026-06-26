# AI-Powered Knowledge Quiz Builder

A full-stack quiz builder that generates topic-based multiple-choice quizzes with Groq, enriches prompts with Wikipedia context, stores quizzes and attempts in MongoDB, and gives learners feedback, results, history, and statistics.

## Features

- Email/password authentication with JWT-protected routes
- AI quiz generation from a topic
- Wikipedia retrieval for generation context
- Quiz attempt workflow with local answer state
- Quiz submission, scoring, explanations, and detailed feedback
- Results page with score visualization and question review
- History dashboard with statistics, filters, pagination, review links, and optional deletion
- Responsive React UI built with Material UI
- Standardized backend error responses and centralized exception handling

## Architecture

The project uses a feature-oriented frontend and layered backend.

- `frontend/` contains the React 19 Vite app.
- `backend/` contains the FastAPI API.
- MongoDB stores users, generated quizzes, and quiz attempts.
- Groq generates quiz content.
- Wikipedia retrieval provides contextual source material for prompts.

Backend request flow:

```text
router -> dependency -> service -> repository -> MongoDB
```

Frontend request flow:

```text
page -> component/hook -> service/api -> Axios -> FastAPI
```

## Tech Stack

- Frontend: React 19, Vite, React Router, Material UI, React Query, Zustand, Axios, React Hook Form, Zod
- Backend: FastAPI, Pydantic v2, Motor, MongoDB, python-jose, passlib, httpx
- AI/Retrieval: Groq API, Wikipedia API
- Tooling: ESLint, Prettier, Pytest

## Folder Structure

```text
backend/
  app/
    constants/       Shared backend constants
    core/            Settings, security, logging
    db/              Mongo connection and indexes
    dependencies/    FastAPI dependency providers
    exceptions/      Custom exceptions and handlers
    middleware/      CORS and request logging
    models/          Database-facing models
    repositories/    MongoDB data access
    routers/         API routes
    schemas/         Pydantic request/response models
    services/        Business logic and integrations
    utils/           Shared helpers
  tests/             Backend tests

frontend/
  src/
    app/             React Query setup
    components/      Shared UI, common, and layout components
    constants/       Route and app constants
    features/        Auth, quiz, results, history modules
    hooks/           Shared hooks
    layouts/         Public/protected layout shells
    pages/           Route wrappers
    routes/          Route declarations
    services/        Axios client
    store/           Zustand stores
    theme/           Material UI theme
    utils/           Shared frontend utilities
```

## Setup Instructions

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000` by default.

### Frontend

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

The client runs at `http://localhost:5173` by default.

## Environment Variables

### Backend

```text
APP_NAME
APP_VERSION
APP_ENV
API_PREFIX
MONGODB_URL
DATABASE_NAME
JWT_SECRET_KEY
JWT_ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES
GROQ_API_KEY
GROQ_MODEL
GROQ_TEMPERATURE
GROQ_MAX_TOKENS
GROQ_TIMEOUT
WIKIPEDIA_API_URL
WIKIPEDIA_API_BASE
WIKIPEDIA_MAX_CONTENT_LENGTH
WIKIPEDIA_TIMEOUT
FRONTEND_URL
CORS_ALLOWED_ORIGINS
LOG_LEVEL
```

### Frontend

```text
VITE_APP_NAME
VITE_API_BASE_URL
VITE_API_TIMEOUT_MS
VITE_AUTH_TOKEN_STORAGE_KEY
VITE_APP_ENV
```

Set `VITE_API_BASE_URL=http://localhost:8000/api/v1` for local development.

## API Endpoints

Authentication:

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`

Quiz:

- `POST /api/v1/quiz/generate`
- `POST /api/v1/quiz/submit`
- `GET /api/v1/quiz/attempt/{attempt_id}`

History:

- `GET /api/v1/history?page=1&limit=10`
- `GET /api/v1/history/attempt/{attempt_id}`
- `GET /api/v1/history/stats`
- `DELETE /api/v1/history/attempt/{attempt_id}`

Health and docs:

- `GET /health`
- `GET /docs`
- `GET /redoc`

## Application Flow

```text
Register/Login
  -> Dashboard
  -> Generate Quiz
  -> Attempt Quiz
  -> Submit
  -> Results and Review
  -> History and Statistics
```

## Screenshots Placeholder

- Dashboard
- Quiz generation
- Quiz attempt
- Results and review
- History dashboard

## Quality Checklist

- Authentication works
- Quiz generation works
- Submission works
- Feedback works
- History works
- Statistics work
- Protected routes work
- Error handling works
- Loading states work
- Responsive UI works
- Environment variables documented
- Shared utilities exist for responses, formatting, storage, dates, and ObjectId handling
- Feature-based frontend and layered backend architecture maintained

## Code Quality Notes

- Backend repositories are kept database-focused; services coordinate business logic.
- React Query owns server state; Zustand stores auth/session state and the active generated quiz.
- API modules centralize HTTP calls by feature.
- UI modules are split into reusable cards, forms, loaders, empty states, and page components.
- Error toasts are handled close to query/mutation hooks for consistent UX.

## Future Improvements

- Persist in-progress quiz attempts across refreshes
- Add richer analytics and progress trends
- Add route-level code splitting to reduce the frontend production bundle
- Add integration tests for the full quiz lifecycle
- Add accessibility snapshots for the quiz attempt workflow
