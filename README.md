# Documentação

Como iniciar um projeto Python com UV como mantenedor de pacotes

## Inicilizar com UV o projeto
`uv init .` 

## Adicionar novas dependencias

`uv add ruff flask mysql-connector-python`

`uv add flask` por separado

## Rodar o projeto com atualização

Copie `.env.example` para `.env` e preencha as credenciais do banco.

`uv run --env-file .env flask --app app run --debug`

## Testes

`uv run pytest`

## Arquitetura (Clean Architecture, modular por feature)

```
app/
  __init__.py            # create_app: composition root, único lugar com implementações concretas
  config.py              # configuração lida do ambiente
  shared/                # código comum a todos os módulos
    domain/errors.py     # DomainError, ValidationError, NotFoundError
    infrastructure/      # MySQLDatabase (conexão/cursor)
    presentation/        # tradução de erros de domínio para HTTP
  modules/
    users/
      domain/            # entidade User + porta UserRepository (sem Flask, sem MySQL)
      application/       # UserService: casos de uso
      infrastructure/    # MySQLUserRepository: implementa a porta
      presentation/      # blueprint Flask
    health/
      presentation/
  templates/
tests/                   # espelha app/modules; usa repositório em memória
```

Regra de dependência: `presentation` e `infrastructure` dependem de `application`, que depende de `domain`. Nunca o contrário.

Novo módulo: criar `app/modules/<nome>/` com as mesmas quatro camadas e registrar o blueprint em `create_app`. Um módulo não importa o interior de outro.


### teste

aqui é um projeto de teste
teste diferente
