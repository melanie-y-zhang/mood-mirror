# 🌸 love garden 🌸
i thought of this idea during a long-distance relationship—we wanted a fun way to connect from a distance

the love garden is a real-time shared virtual garden that blooms with flowers when you and your partner smile! built with WebRTC video calling, AI-powered smile detection, and synchronized animations.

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
pip install -r requirements.txt
```

4. download face-api.js and models
```
# Download face-api.min.js
curl -o static/face-api.min.js https://cdn.jsdelivr.net/npm/face-api.js@0.22.2/dist/face-api.min.js

# Create models directory
mkdir -p static/models
   
# Download TinyFaceDetector models
curl -o static/models/tiny_face_detector_model-weights_manifest.json https://raw.githubusercontent.com/justadudewhohacks/face-api.js/master/weights/tiny_face_detector_model-weights_manifest.json

curl -o static/models/tiny_face_detector_model-shard1 https://raw.githubusercontent.com/justadudewhohacks/face-api.js/master/weights/tiny_face_detector_model-shard1
   
# Download FaceExpressionNet models  
curl -o static/models/face_expression_model-weights_manifest.json https://raw.githubusercontent.com/justadudewhohacks/face-api.js/master/weights/face_expression_model-weights_manifest.json

curl -o static/models/face_expression_model-shard1 https://raw.githubusercontent.com/justadudewhohacks/face-api.js/master/weights/face_expression_model-shard1
```

your folder structure should look like this:

```
mood-garden/
   ├── app.py
   ├── templates/
   │   └── index.html
   └── static/
       ├── face-api.min.js
       └── models/
           ├── tiny_face_detector_model-weights_manifest.json
           ├── tiny_face_detector_model-shard1
           ├── face_expression_model-weights_manifest.json
           └── face_expression_model-shard1
```

5. start the server `python app.py`

6. access locally via `http://localhost:5000` for solo testing OR use ngrok for remote access & shareable link

`ngrok http 5000`

(you will have to install ngrok and make a free account)

7. share the link with your partner and smile!

# license
this project is open source and available under the [MIT License].

credits to [@justadudewhohacks](https://github.com/justadudewhohacks/) for Face-API and face expression models!
