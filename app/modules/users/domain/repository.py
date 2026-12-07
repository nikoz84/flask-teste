from typing import Protocol

from app.modules.users.domain.user import User


class UserRepository(Protocol):
    """Porta de persistência. Implementações ficam em infrastructure/."""

    def list(self) -> list[User]: ...

    def get(self, user_id: int) -> User | None: ...

    def add(self, user: User) -> int:
        """Persiste e devolve o id gerado."""
        ...

    def update(self, user: User) -> None: ...

    def delete(self, user_id: int) -> bool:
        """Devolve False se o usuário não existia."""
        ...
