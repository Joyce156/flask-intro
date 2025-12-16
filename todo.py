from flask import Flask, jsonify, request

app = Flask(__name__)

# -----------------------------
# In-memory storage (no database)
# -----------------------------
todos = []
current_id = 1  # Used to generate unique IDs


# -----------------------------
# GET /todos
# Get all todos
# -----------------------------
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200


# -----------------------------
# GET /todos/<id>
# Get a single todo by ID
# -----------------------------
@app.route("/todos/<int:id>", methods=["GET"])
def get_todo(id):
    for todo in todos:
        if todo["id"] == id:
            return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404


# -----------------------------
# POST /todos
# Create a new todo
# -----------------------------
@app.route("/todos", methods=["POST"])
def create_todo():
    global current_id

    data = request.get_json()

    # Basic validation
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    new_todo = {
        "id": current_id,
        "title": data["title"],
        "completed": False
    }

    todos.append(new_todo)
    current_id += 1

    return jsonify(new_todo), 201


# -----------------------------
# PUT /todos/<id>
# Update an existing todo
# -----------------------------
@app.route("/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    data = request.get_json()

    for todo in todos:
        if todo["id"] == id:
            # Update fields if provided
            todo["title"] = data.get("title", todo["title"])
            todo["completed"] = data.get("completed", todo["completed"])
            return jsonify(todo), 200

    return jsonify({"error": "Todo not found"}), 404


# -----------------------------
# DELETE /todos/<id>
# Delete a todo
# -----------------------------
@app.route("/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):
    for todo in todos:
        if todo["id"] == id:
            todos.remove(todo)
            return jsonify({"message": "Todo deleted"}), 200

    return jsonify({"error": "Todo not found"}), 404


# -----------------------------
# Run the Flask app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
