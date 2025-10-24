from flask import Flask, request, jsonify
app = Flask(__name__)
    1: {'name': 'Alice', 'email': 'alice@example.com'},
    2: {'name': 'Bob', 'email': 'bob@example.com'}
}
current_id = 3
@app.route('/users', methods=['GET'])
def get_users():
    user_list = [{"id": uid, **data} for uid, data in users.items()]
    return jsonify(user_list), 200
@app.route('/users', methods=['POST'])
def create_user():
        global current_id
    if not request.json or 'name' not in request.json or 'email' not in request.json:
        return jsonify({'error': 'Missing name or email in request body'}), 400
    new_user_data = {
        'name': request.json['name'],
        'email': request.json['email']
    } 
    users[current_id] = new_user_data
    response = {"id": current_id, **new_user_data}
    current_id += 1
    return jsonify(response), 201
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Retrieves a single user by their unique ID."""
    user = users.get(user_id)
    if user:
        return jsonify({"id": user_id, **user}), 200
    return jsonify({'error': 'User not found'}), 404
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    if not request.json:
        return jsonify({'error': 'Invalid JSON request'}), 400
    user = users[user_id]
    if 'name' in request.json:
        user['name'] = request.json['name']
    if 'email' in request.json:
        user['email'] = request.json['email']
    return jsonify({"id": user_id, **user}), 200
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    del users[user_id]
    return '', 204
if __name__ == '__main__':
    app.run(debug=True)

