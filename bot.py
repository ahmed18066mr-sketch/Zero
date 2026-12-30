import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

@app.route("/")
def home():
    return "ZERO Bridge is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    msg = data.get("message", {})

    chat = msg.get("chat", {})
    text = msg.get("text", "")

    if text == "/id":
        requests.post(
            f"{API}/sendMessage",
            json={
                "chat_id": chat["id"],
                "text": f"Chat ID: {chat['id']}"
            }
        )

    return {"ok": True}

if __name__ == "__main__":
    url = os.environ["RENDER_EXTERNAL_URL"]
    requests.post(
        f"{API}/setWebhook",
        json={"url": url + "/webhook"}
    )

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
