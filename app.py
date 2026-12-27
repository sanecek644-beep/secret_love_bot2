import os
import requests
from flask import Flask, request, send_from_directory, jsonify

app = Flask(__name__, static_folder="static")
TOKEN = os.environ.get("BOT_TOKEN", "").strip()
APP_URL = os.environ.get("APP_URL", "").strip().rstrip("/")
API = f"https://api.telegram.org/bot{TOKEN}"

def tg(method, payload):
    if not TOKEN:
        return
    try:
        requests.post(f"{API}/{method}", json=payload, timeout=15)
    except requests.RequestException:
        pass

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.get("/health")
def health():
    return jsonify(ok=True)

@app.post("/webhook")
def webhook():
    update = request.get_json(silent=True) or {}
    msg = update.get("message", {})
    chat_id = msg.get("chat", {}).get("id")
    text = msg.get("text", "")
    if chat_id and text.startswith("/start"):
        keyboard = {
            "inline_keyboard": [[{
                "text": "❤️ Открыть секретное послание",
                "web_app": {"url": APP_URL}
            }]]
        }
        tg("sendMessage", {
            "chat_id": chat_id,
            "text": "У меня для тебя кое-что особенное… ❤️\nНажми на кнопку ниже.",
            "reply_markup": keyboard
        })
    elif chat_id:
        tg("sendMessage", {
            "chat_id": chat_id,
            "text": "Нажми /start, чтобы открыть секретное послание ❤️"
        })
    return jsonify(ok=True)

@app.get("/setup")
def setup():
    if not TOKEN or not APP_URL:
        return jsonify(error="Set BOT_TOKEN and APP_URL environment variables"), 400
    result = requests.post(f"{API}/setWebhook", json={
        "url": APP_URL + "/webhook",
        "allowed_updates": ["message"]
    }, timeout=20).json()
    return jsonify(result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
