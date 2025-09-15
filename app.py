from flask import Flask, request, jsonify
import whisper
import tempfile
import os


app = Flask(__name__)
ffmpeg_path = r"C:\Users\kevin\Downloads\ffmpeg-8.0-full_build\bin\ffmpeg.exe"

os.environ["PATH"] += os.pathsep + os.path.dirname(ffmpeg_path)

# Cargar modelo (puedes cambiar a tiny, base, small, medium, large)
model = whisper.load_model("base")

@app.route("/transcribe", methods=["POST"])
def transcribe_audio():
    if "file" not in request.files:
        return jsonify({"error": "No se envió ningún archivo"}), 400

    file = request.files["file"]

    # Guardar temporalmente el archivo
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        file.save(tmp.name)
        result = model.transcribe(tmp.name)

    return jsonify({"text": result["text"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

#docker build -t whisper-api .
#docker run -d -p 5000:5000 whisper-api

