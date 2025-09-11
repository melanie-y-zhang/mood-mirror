from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
import logging

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# Keep track of connected users for debugging
connected_users = set()

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("connect")
def handle_connect():
    print(f"User connected. Total users: {len(connected_users) + 1}")
    connected_users.add(request.sid)
    emit("user_count", {"count": len(connected_users)}, broadcast=True)

@socketio.on("disconnect")
def handle_disconnect():
    print(f"User disconnected. Total users: {len(connected_users) - 1}")
    connected_users.discard(request.sid)
    emit("user_count", {"count": len(connected_users)}, broadcast=True)

# Garden smile event - broadcast to ALL clients
@socketio.on("smile")
def handle_smile(data):
    print(f"Smile detected from {data.get('user', 'unknown')}")
    # Broadcast to all connected clients (including sender)
    emit("grow", {
        "user": data.get("user", "someone"), 
        "timestamp": data.get("timestamp")
    }, broadcast=True)

# WebRTC signaling events
@socketio.on("webrtc-offer")
def webrtc_offer(data):
    print("WebRTC offer received, broadcasting...")
    emit("webrtc-offer", data, broadcast=True, include_self=False)

@socketio.on("webrtc-answer")
def webrtc_answer(data):
    print("WebRTC answer received, broadcasting...")
    emit("webrtc-answer", data, broadcast=True, include_self=False)

@socketio.on("webrtc-ice-candidate")
def webrtc_ice_candidate(data):
    emit("webrtc-ice-candidate", data, broadcast=True, include_self=False)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)