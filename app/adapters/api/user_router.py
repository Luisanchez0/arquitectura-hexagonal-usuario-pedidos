from fastapi import APIRouter
from app.application.user.use_cases import CreateUserUseCase
from app.infrastructure.db.user_repository import InMemoryUserRepository

router = APIRouter()
repo = InMemoryUserRepository()
use_case = CreateUserUseCase(repo)

@router.post("/users")
def create_user(name: str, email: str):
    return use_case.execute(name, email)
