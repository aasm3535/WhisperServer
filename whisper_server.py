import whisper
import tempfile
import os
from flask import Flask, request, jsonify

# Загрузи модель Whisper (варианты: "tiny", "base", "small", "medium", "large" или "large-v3" для лучшего качества/скорости)
model = whisper.load_model("base")

app = Flask(__name__)

print("Model loaded and server starting on http://127.0.0.1:5000")

@app.route("/transcribe", methods=["POST"])
def transcribe():
    try:
        # Проверяем наличие аудиофайла в multipart/form-data (поле "audio")
        if "audio" not in request.files:
            return jsonify({"error": "No audio file provided"}), 400
        
        file = request.files["audio"]
        if file.filename == "":
            return jsonify({"error": "No audio file selected"}), 400
        
        # Сохраняем файл во временный файл (с расширением для Whisper)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
            audio_bytes = file.read()
            if len(audio_bytes) == 0:
                return jsonify({"error": "Audio file is empty"}), 400
            
            temp_file.write(audio_bytes)
            temp_file_path = temp_file.name
        
        # Транскрибируем аудио (Whisper автоматически конвертирует MP3)
        result = model.transcribe(temp_file_path)
        
        # Удаляем временный файл
        os.unlink(temp_file_path)
        
        # Возвращаем результат: текст, язык и длительность
        return jsonify({
            "text": result["text"].strip(),
            "language": result.get("language", "unknown"),
            "duration": result.get("duration", 0)
        })
        
    except Exception as e:
        print(f"Error during transcription: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)  # debug=True для разработки