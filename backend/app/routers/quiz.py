"""Quiz generation routes."""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.dependencies.auth import get_current_active_user
from app.dependencies.db_dependency import get_db
from app.repositories.quiz_repository import QuizRepository
from app.schemas.quiz_generation import GenerateQuizRequest, GenerateQuizResponse
from app.schemas.user import UserResponse
from app.services.ai.groq_service import GroqQuizService, get_groq_quiz_service
from app.services.quiz.quiz_generation_service import QuizGenerationService
from app.services.retrieval.wikipedia_service import (
    WikipediaRetrievalService,
    get_wikipedia_retrieval_service,
)


router = APIRouter(prefix="/quiz", tags=["Quiz"])


def get_quiz_generation_service(
    database: Annotated[AsyncIOMotorDatabase[Any], Depends(get_db)],
    groq_service: Annotated[GroqQuizService, Depends(get_groq_quiz_service)],
    wikipedia_service: Annotated[
        WikipediaRetrievalService,
        Depends(get_wikipedia_retrieval_service),
    ],
) -> QuizGenerationService:
    """Create the quiz generation service from request dependencies."""
    quiz_repository = QuizRepository(database)
    return QuizGenerationService(
        quiz_repository=quiz_repository,
        groq_service=groq_service,
        wikipedia_service=wikipedia_service,
    )


@router.post(
    "/generate",
    response_model=GenerateQuizResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Generate a quiz from a topic",
)
async def generate_quiz(
    payload: GenerateQuizRequest,
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    quiz_generation_service: Annotated[
        QuizGenerationService,
        Depends(get_quiz_generation_service),
    ],
) -> GenerateQuizResponse:
    """Generate and persist a quiz for the authenticated user."""
    return await quiz_generation_service.generate_quiz(
        topic=payload.topic,
        user_id=current_user.id,
    )
