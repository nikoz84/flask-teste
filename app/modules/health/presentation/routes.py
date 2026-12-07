from collections.abc import Callable

from flask import Blueprint, jsonify


def create_health_blueprint(current_database: Callable[[], str | None]) -> Blueprint:
    bp = Blueprint("health", __name__)

    @bp.get("/check")
    def check_connection():
        nome_do_banco = current_database()

        if not nome_do_banco:
            return jsonify({"status": "error", "message": "Não foi possível conectar ao banco"}), 500

        return jsonify({"status": "ok", "database": nome_do_banco})

    return bp
