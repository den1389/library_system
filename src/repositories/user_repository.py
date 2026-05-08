from typing import List, Optional
from src.models.user import User


class UserRepository:
    def __init__(self):
        self._users: dict[int, User] = {}
        self._next_id: int = 1

    def add(self, name: str, email: str) -> User:
        if any(u.email == email for u in self._users.values()):
            raise ValueError(f"User with email '{email}' already exists.")
        user = User(id=self._next_id, name=name, email=email)
        self._users[self._next_id] = user
        self._next_id += 1
        return user

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self._users.get(user_id)

    def get_all(self) -> List[User]:
        return list(self._users.values())

    def save(self, user: User) -> User:
        self._users[user.id] = user
        return user
