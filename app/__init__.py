from flask import Flask

from app.config import DatabaseConfig
from app.modules.health.presentation.routes import create_health_blueprint
from app.modules.users.application.user_service import UserService
from app.modules.users.domain.repository import UserRepository
from app.modules.users.infrastructure.mysql_user_repository import MySQLUserRepository
from app.modules.users.presentation.routes import create_users_blueprint
from app.shared.infrastructure.mysql import MySQLDatabase
from app.shared.presentation.error_handlers import register_error_handlers


def create_app(user_repository: UserRepository | None = None) -> Flask:
    """Composition root: único lugar que conhece as implementações concretas."""
    app = Flask(__name__)

    db = MySQLDatabase(DatabaseConfig.from_env())
    user_service = UserService(user_repository or MySQLUserRepository(db))

    app.register_blueprint(create_health_blueprint(db.current_database))
    app.register_blueprint(create_users_blueprint(user_service))
    register_error_handlers(app)

    return app
