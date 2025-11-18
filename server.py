from flask import Flask, request, jsonify
import json
import servo
import time

app = Flask(__name__)

with open('config.json', 'r') as f:
    js = json.load(f)
SECRET_TOKEN = js['secret']

@app.route('/')
def home():
    return "online"

@app.route('/unlock-door', methods=['GET'])
def unlockDoor():
    # Get the token from the Authorization header
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        return jsonify({"error": "Authorization header missing"}), 401
    
    # Expected format: "Bearer <token>"
    parts = auth_header.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return jsonify({"error": "Invalid authorization format"}), 401
    
    # Authentication Check
    token = parts[1]
    if token != SECRET_TOKEN:
        return jsonify({"error": "Invalid token"}), 403
    
    # Unlock door here
    servo.rotate_servo(180)
    time.sleep(10)
    servo.rotate_servo(0)
    
    return jsonify({"message": "Unlocking door"})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port="8080")
