import pytest

from app import create_app
from app.modules.users.application.user_service import UserService
from app.shared.domain.errors import NotFoundError, ValidationError
from tests.users.fakes import InMemoryUserRepository


@pytest.fixture
def service():
    return UserService(InMemoryUserRepository())


@pytest.fixture
def client():
    return create_app(user_repository=InMemoryUserRepository()).test_client()


def test_create_requires_nome_and_email(service):
    with pytest.raises(ValidationError):
        service.create("", "a@b.com")
    with pytest.raises(ValidationError):
        service.create("Ana", None)


def test_update_with_same_data_is_not_a_404(service):
    user = service.create("Ana", "ana@b.com")
    assert service.update(user.id, "Ana", "ana@b.com").nome == "Ana"


def test_missing_user_raises_not_found(service):
    with pytest.raises(NotFoundError):
        service.get(99)
    with pytest.raises(NotFoundError):
        service.update(99, "Ana", "ana@b.com")
    with pytest.raises(NotFoundError):
        service.delete(99)


def test_crud_over_http(client):
    created = client.post("/users", json={"nome": "Ana", "email": "ana@b.com"})
    assert created.status_code == 201
    assert created.json["user"] == {
        "id": 1,
        "nome": "Ana",
        "email": "ana@b.com",
        "birth_date": None,
        "created_at": None,
    }

    assert client.get("/users").json["users"][0]["nome"] == "Ana"

    edited = client.put("/users/1", json={"nome": "Ana B", "email": "ana@b.com"})
    assert edited.json["user"]["nome"] == "Ana B"

    assert client.delete("/users/1").json == {
        "status": "ok",
        "message": "Usuário removido com sucesso",
    }
    assert client.get("/users/1").status_code == 404


def test_http_errors_keep_json_contract(client):
    invalid = client.post("/users", json={"nome": "Ana"})
    assert invalid.status_code == 400
    assert invalid.json == {
        "status": "error",
        "message": "Campos 'nome' e 'email' são obrigatórios",
    }

    missing = client.get("/users/99")
    assert missing.status_code == 404
    assert missing.json == {"status": "error", "message": "Usuário não encontrado"}


def test_template_page_renders(client):
    response = client.get("/template")
    assert response.status_code == 200
    assert "Welcome, Miguel!" in response.text
