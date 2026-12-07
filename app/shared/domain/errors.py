class DomainError(Exception):
    """Erro de regra de negócio. A camada de apresentação traduz para HTTP."""


class ValidationError(DomainError):
    pass


class NotFoundError(DomainError):
    pass
