from app.modules.users.domain.repository import UserRepository
from app.modules.users.domain.user import User
from app.shared.domain.errors import NotFoundError


class UserService:
    """Casos de uso de usuários. Depende só da porta UserRepository."""

    def __init__(self, users: UserRepository):
        self._users = users

    def list(self) -> list[User]:
        return self._users.list()

    def get(self, user_id: int) -> User:
        user = self._users.get(user_id)
        if user is None:
            raise NotFoundError("Usuário não encontrado")
        return user

    def create(self, nome: str, email: str, birth_date=None) -> User:
        user_id = self._users.add(User(nome=nome, email=email, birth_date=birth_date))
        return self.get(user_id)

    def update(self, user_id: int, nome: str, email: str, birth_date=None) -> User:
        changed = User(id=user_id, nome=nome, email=email, birth_date=birth_date)
        self.get(user_id)
        self._users.update(changed)
        return self.get(user_id)

    def delete(self, user_id: int) -> None:
        if not self._users.delete(user_id):
            raise NotFoundError("Usuário não encontrado")
