from app.domain.user.entities import User
from app.domain.user.repository import UserRepository

class CreateUserUseCase:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, name: str, email: str) -> User:
        user = User(id=0, name=name, email=email)
        return self.repository.create(user)
