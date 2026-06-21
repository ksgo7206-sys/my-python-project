from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    user_message = ""

    if request.method == "POST": 
        user_message = request.form.get("message", "")
        #делаем отправку данных 

        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "phone-assistant",
                    "prompt": user_message,
                    "stream": False
                }
            )

            data = response.json()
            answer = data.get("response", "Нет ответа от модели")
            #конец отправки данных 

        except Exception as e:
            answer = f"Ошибка: {e}"

    return render_template(
        "index.html",
        answer=answer,
        user_message=user_message
    )

if __name__ == "__main__":
    app.run(debug=True)