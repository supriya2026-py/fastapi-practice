from flask import Flask, request, jsonify
app = Flask(__name__)

teachers = [
    {"id": 1, "name": "Sir", "subject": "Maths", "salary": 40000}
]

@app.route('/teachers/<int:id>', methods=['PATCH'])

def patch_teacher(id):
    for t in teachers:
        if t["id"] == id:
            t.update(request.json)
            return jsonify(t), 200
    return jsonify({"message": "Teacher Not Found"}), 404

if __name__ == "__main__":
     app.run(debug=True)