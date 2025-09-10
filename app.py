import os
import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv

# Load environment variables from a .env file if present
load_dotenv()

app = Flask(__name__)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")  # change if you prefer another model

if not OPENAI_API_KEY:
    raise RuntimeError("Missing OPENAI_API_KEY. Set it in your environment or .env file.")

@app.route("/health", methods=["GET"])
def health():
    return {"status": "ok"}

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        user_message = data.get("message")
        if not user_message:
            return jsonify({"error": "'message' is required in JSON body"}), 400

        payload = {
            "model": DEFAULT_MODEL,
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_message},
            ],
            "temperature": float(data.get("temperature", 0.7)),
            "max_tokens": int(data.get("max_tokens", 512)),
        }

        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }

        r = requests.post(OPENAI_API_URL, json=payload, headers=headers, timeout=60)
        if r.status_code != 200:
            return jsonify({"error": "OpenAI API error", "details": r.text}), r.status_code

        resp = r.json()
        # Extract the assistant's reply safely
        reply = (
            resp.get("choices", [{}])[0]
                .get("message", {})
                .get("content", "")
        )
        return jsonify({"reply": reply, "model": resp.get("model", DEFAULT_MODEL)})

    except Exception as e:
        return jsonify({"error": "Server error", "details": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
