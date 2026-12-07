from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

from app.shared.domain.errors import NotFoundError, ValidationError


def register_error_handlers(app: Flask) -> None:
    def error(message: str, status: int):
        return jsonify({"status": "error", "message": message}), status

    @app.errorhandler(ValidationError)
    def handle_validation(e):
        return error(str(e), 400)

    @app.errorhandler(NotFoundError)
    def handle_not_found(e):
        return error(str(e), 404)

    @app.errorhandler(Exception)
    def handle_unexpected(e):
        if isinstance(e, HTTPException):
            return e
        app.logger.exception("Erro não tratado")
        return error("Erro interno do servidor", 500)
