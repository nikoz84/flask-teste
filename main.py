from flask import Flask, jsonify, request
from database import connect_to_mysql, getAllUsers, getUserByID, createUser, updateUser, deleteUser

app = Flask(__name__)

@app.route("/check")
def check_connection():
    nome_do_banco = connect_to_mysql()

    if not nome_do_banco:
        return jsonify({"status": "error", "message": "Não foi possível conectar ao banco"}), 500

    return jsonify({"status": "ok", "database": nome_do_banco})

@app.route("/users", methods=["GET"])
def list_users():
    users = getAllUsers()
    return jsonify({"status": "ok", "users": users})

@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()
    if not data or not data.get("nome") or not data.get("email"):
        return jsonify({"status": "error", "message": "Campos 'nome' e 'email' são obrigatórios"}), 400

    user_id = createUser(data["nome"], data["email"], data.get("birth_date"))
    if not user_id:
        return jsonify({"status": "error", "message": "Erro ao criar usuário"}), 500

    user = getUserByID(user_id)
    return jsonify({"status": "ok", "user": user}), 201

@app.route("/users/<int:id>", methods=["GET"])
def user_by_id(id):
    user = getUserByID(id)

    if not user:
        return jsonify({"status": "error", "message": "Usuário não encontrado"}), 404

    return jsonify({"status": "ok", "user": user})

@app.route("/users/<int:id>", methods=["PUT"])
def edit_user(id):
    data = request.get_json()
    if not data or not data.get("nome") or not data.get("email"):
        return jsonify({"status": "error", "message": "Campos 'nome' e 'email' são obrigatórios"}), 400

    rows = updateUser(id, data["nome"], data["email"], data.get("birth_date"))
    if rows == 0:
        return jsonify({"status": "error", "message": "Usuário não encontrado"}), 404

    user = getUserByID(id)
    return jsonify({"status": "ok", "user": user})

@app.route("/users/<int:id>", methods=["DELETE"])
def remove_user(id):
    rows = deleteUser(id)
    if rows == 0:
        return jsonify({"status": "error", "message": "Usuário não encontrado"}), 404

    return jsonify({"status": "ok", "message": "Usuário removido com sucesso"})

if __name__ == "__main__":
    app.run(debug=True)
