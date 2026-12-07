from dataclasses import dataclass
from datetime import date, datetime

from app.shared.domain.errors import ValidationError


@dataclass
class User:
    nome: str
    email: str
    birth_date: date | str | None = None
    id: int | None = None
    created_at: datetime | None = None

    def __post_init__(self):
        if not self.nome or not self.email:
            raise ValidationError("Campos 'nome' e 'email' são obrigatórios")
