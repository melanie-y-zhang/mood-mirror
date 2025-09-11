# 🌸 love garden 🌸
A real-time shared virtual garden that blooms with flowers when you and your partner smile! Built with WebRTC video calling, AI-powered smile detection, and synchronized animations.

# tech stack
- Backend: Flask, Flask-SocketIO
- Frontend: HTML5 Canvas, JS, WebRTC
- AI: Face-API.js for facial expression detection
- Real-time communication: WebSocket, WebRTC

# want to try it for yourself?
1. clone the repo

2. create a virtual environment
```
python -m venv venv
source venv/bin/activate
```

3. install dependencies
```
pip install flask flask-socketio
```

4. download models
5. start the server `python app.py`

6. access locally via `http://localhost:5000` for solo testing OR use ngrok for remote access & shareable link

`ngrok http 5000`