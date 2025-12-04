from flask import Flask, request, jsonify
from flask_cors import CORS
import json, os

app = Flask(__name__)
CORS(app)

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({"users": {}}, f)
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/signup", methods=["POST"])
def signup():
    data = load_data()
    body = request.json
    username = body["username"]
    password = body["password"]

    if username in data["users"]:
        return jsonify({"status": "error", "message": "Username already exists"})

    data["users"][username] = {"password": password, "tasks": []}
    save_data(data)
    return jsonify({"status": "success", "message": "Signup successful"})

@app.route("/login", methods=["POST"])
def login():
    data = load_data()
    body = request.json
    username = body["username"]
    password = body["password"]

    if username not in data["users"]:
        return jsonify({"status": "error", "message": "User not found"})
    if data["users"][username]["password"] != password:
        return jsonify({"status": "error", "message": "Incorrect password"})

    return jsonify({"status": "success", "message": "Login successful"})

@app.route("/tasks/<username>", methods=["GET"])
def get_tasks(username):
    data = load_data()
    return jsonify(data["users"][username]["tasks"])

@app.route("/tasks/<username>", methods=["POST"])
def add_task(username):
    body = request.json
    data = load_data()
    task = {"id": len(data["users"][username]["tasks"]) + 1, "text": body["text"]}
    data["users"][username]["tasks"].append(task)
    save_data(data)
    return jsonify({"status": "success", "task": task})

@app.route("/tasks/<username>/<int:task_id>", methods=["DELETE"])
def delete_task(username, task_id):
    data = load_data()
    tasks = data["users"][username]["tasks"]
    tasks = [t for t in tasks if t["id"] != task_id]
    data["users"][username]["tasks"] = tasks
    save_data(data)
    return jsonify({"status": "success"})

@app.route("/tasks/<username>/<int:task_id>", methods=["PUT"])
def edit_task(username, task_id):
    body = request.json
    new_text = body["text"]
    data = load_data()
    for task in data["users"][username]["tasks"]:
        if task["id"] == task_id:
            task["text"] = new_text
    save_data(data)
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
