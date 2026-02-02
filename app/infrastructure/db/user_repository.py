from app.domain.user.repository import UserRepository
from app.domain.user.entities import User

class InMemoryUserRepository(UserRepository):

    def __init__(self):
        self.users = []
        self.counter = 1

    def create(self, user: User) -> User:
        user.id = self.counter
        self.counter += 1
        self.users.append(user)
        return user

    def get_by_id(self, user_id: int) -> User:
        return next(u for u in self.users if u.id == user_id)
