from flask import Flask, request, jsonify
from models import init_db, add_user, get_users

app = Flask(__name__)
init_db()  # инициализация базы данных

@app.route('/api/users', methods=['GET'])
def list_users():
    users = get_users()
    return jsonify(users)

@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    if not name or not email:
        return jsonify({"error": "Name and email required"}), 400
    add_user(name, email)
    return jsonify({"message": "User added"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
