from flask import Flask, render_template, request, jsonify
from src.chatbot import ChatBot  # Import your chatbot logic from src folder

app = Flask(__name__)
bot = ChatBot()

@app.route("/")
def home():
    return render_template("index.html")  # Serve chat UI

@app.route("/get_response", methods=["POST"])
def get_response():
    payload = request.get_json(silent=True)
    user_message = payload.get("message") if isinstance(payload, dict) else None
    if not isinstance(user_message, str) or not user_message.strip() or len(user_message) > 100:
        return jsonify({"response": "Enter a topic of up to 100 characters."}), 400
    bot_reply = bot.get_response(user_message)
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run()
