from flask import Flask, request, jsonify

app = Flask(__name__)

# Données d'exemple
users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]

# Route de base
@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Bienvenue sur l'API de test!"})

# GET: Récupérer tous les utilisateurs
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# GET: Récupérer un utilisateur par ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "Utilisateur non trouvé", "status": 404}), 404

# POST: Créer un nouvel utilisateur
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"error": "Les champs 'name' et 'email' sont requis"}), 400
    
    new_user = {
        "id": max([u['id'] for u in users]) + 1 if users else 1,
        "name": data['name'],
        "email": data['email']
    }
    users.append(new_user)
    return jsonify(new_user), 201

# PUT: Mettre à jour un utilisateur
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = next((u for u in users if u['id'] == user_id), None)
    if not user:
        return jsonify({"error": "Utilisateur non trouvé"}), 404
    
    data = request.get_json()
    user['name'] = data.get('name', user['name'])
    user['email'] = data.get('email', user['email'])
    return jsonify(user), 200

# DELETE: Supprimer un utilisateur
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    users = [u for u in users if u['id'] != user_id]
    return jsonify({"message": f"Utilisateur {user_id} supprimé"}), 200

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
