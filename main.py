from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Alice", "Age": 20},
    {"id": 2, "name": "Bob", "Age": 22},
    {"id": 3, "name": "Charlie", "Age": 23},
]
@app.route("/")
def home():
    return "Welcome to students API!"

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

if __name__ == "__main__":
    app.run(debug=True,port=5000)