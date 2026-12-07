from app.modules.users.domain.user import User
from app.shared.infrastructure.mysql import MySQLDatabase

COLUMNS = "id, nome, email, birth_date, created_at"


class MySQLUserRepository:
    def __init__(self, db: MySQLDatabase):
        self._db = db

    def list(self) -> list[User]:
        with self._db.cursor(dictionary=True) as cursor:
            cursor.execute(f"SELECT {COLUMNS} FROM usuarios ORDER BY id")
            return [User(**row) for row in cursor.fetchall()]

    def get(self, user_id: int) -> User | None:
        with self._db.cursor(dictionary=True) as cursor:
            cursor.execute(f"SELECT {COLUMNS} FROM usuarios WHERE id = %s", (user_id,))
            row = cursor.fetchone()
            return User(**row) if row else None

    def add(self, user: User) -> int:
        with self._db.cursor(commit=True) as cursor:
            cursor.execute(
                "INSERT INTO usuarios (nome, email, birth_date) VALUES (%s, %s, %s)",
                (user.nome, user.email, user.birth_date),
            )
            return cursor.lastrowid

    def update(self, user: User) -> None:
        with self._db.cursor(commit=True) as cursor:
            cursor.execute(
                "UPDATE usuarios SET nome = %s, email = %s, birth_date = %s WHERE id = %s",
                (user.nome, user.email, user.birth_date, user.id),
            )

    def delete(self, user_id: int) -> bool:
        with self._db.cursor(commit=True) as cursor:
            cursor.execute("DELETE FROM usuarios WHERE id = %s", (user_id,))
            return cursor.rowcount > 0
