from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phone-assistant:latest"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data:
        return jsonify({
            "answer": "Пустой запрос"
        }), 400

    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({
            "answer": "Введите сообщение"
        }), 400

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": user_message,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return jsonify({
            "answer": result.get("response", "Нет ответа от модели")
        })

    except requests.exceptions.RequestException as e:

        print("Ошибка Ollama:", e)

        return jsonify({
            "answer": f"Ошибка подключения к Ollama: {str(e)}"
        }), 500


@app.route("/api/request", methods=["POST"])
def send_request():

    data = request.get_json()

    name = data.get("name", "")
    phone = data.get("phone", "")
    email = data.get("email", "")
    comment = data.get("comment", "")

    prompt = f"""
Ты ассистент компании.

Новая заявка:

Имя: {name}
Телефон: {phone}
Email: {email}
Комментарий: {comment}

Сформируй короткий ответ клиенту (1-2 предложения), подтверди получение заявки.
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phone-assistant:latest",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        result = response.json()

        ai_answer = result.get("response", "Нет ответа")

        return jsonify({
            "success": True,
            "answer": ai_answer
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "answer": f"Ошибка Ollama: {str(e)}"
        })


if __name__ == "__main__":
    app.run(debug=True)