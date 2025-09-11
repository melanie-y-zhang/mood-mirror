from flask import Flask, render_template
from flask_socketio import SocketIO

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def index():
    return render_template("index.html")

# Garden smile event
@socketio.on("smile")
def handle_smile(data):
    socketio.emit("grow", {"user": data["user"]})

# WebRTC signaling
@socketio.on("webrtc-offer")
def webrtc_offer(data):
    socketio.emit("webrtc-offer", data, broadcast=True, include_self=False)

@socketio.on("webrtc-answer")
def webrtc_answer(data):
    socketio.emit("webrtc-answer", data, broadcast=True, include_self=False)

@socketio.on("webrtc-ice-candidate")
def webrtc_ice_candidate(data):
    socketio.emit("webrtc-ice-candidate", data, broadcast=True, include_self=False)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=False)
