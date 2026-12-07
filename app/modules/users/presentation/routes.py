from dataclasses import asdict

from flask import Blueprint, jsonify, render_template, request

from app.modules.users.application.user_service import UserService


def create_users_blueprint(service: UserService) -> Blueprint:
    bp = Blueprint("users", __name__)

    def payload() -> dict:
        data = request.get_json()
        return data if isinstance(data, dict) else {}

    @bp.get("/users")
    def list_users():
        users = [asdict(user) for user in service.list()]
        return jsonify({"status": "ok", "users": users})

    @bp.post("/users")
    def add_user():
        data = payload()
        user = service.create(data.get("nome"), data.get("email"), data.get("birth_date"))
        return jsonify({"status": "ok", "user": asdict(user)}), 201

    @bp.get("/users/<int:id>")
    def user_by_id(id):
        return jsonify({"status": "ok", "user": asdict(service.get(id))})

    @bp.put("/users/<int:id>")
    def edit_user(id):
        data = payload()
        user = service.update(id, data.get("nome"), data.get("email"), data.get("birth_date"))
        return jsonify({"status": "ok", "user": asdict(user)})

    @bp.delete("/users/<int:id>")
    def remove_user(id):
        service.delete(id)
        return jsonify({"status": "ok", "message": "Usuário removido com sucesso"})

    @bp.get("/template")
    def home():
        # Simulated data (normally this would come from your MySQL database)
        current_logged_in_user = "Miguel"

        users_list = [
            {"nome": "Miguel", "email": "miguel@gmail.com"},
            {"nome": "Niko", "email": "niko@gmail.com"},
        ]

        return render_template(
            "index.html",
            user_name=current_logged_in_user,
            team_members=users_list,
        )

    return bp
