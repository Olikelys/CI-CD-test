# app/app.py
from flask import Flask, jsonify, request

app = Flask(__name__)

# Existing deduplication function (placeholder)
def deduplicate(data):
    return list(set(data))

# New user login endpoint (NEW FEATURE)
@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    if username == 'admin' and password == '123456':
        return jsonify({"status": "success", "message": "Login successful"})
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
