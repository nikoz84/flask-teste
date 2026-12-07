from dataclasses import replace

from app.modules.users.domain.user import User


class InMemoryUserRepository:
    def __init__(self):
        self._users: dict[int, User] = {}
        self._next_id = 1

    def list(self) -> list[User]:
        return list(self._users.values())

    def get(self, user_id: int) -> User | None:
        return self._users.get(user_id)

    def add(self, user: User) -> int:
        user_id = self._next_id
        self._next_id += 1
        self._users[user_id] = replace(user, id=user_id)
        return user_id

    def update(self, user: User) -> None:
        self._users[user.id] = user

    def delete(self, user_id: int) -> bool:
        return self._users.pop(user_id, None) is not None
