from flask import Flask, request, jsonify
from flask_cors import CORS
from agente import Agente

app = Flask(__name__)
CORS(app)

agent = Agente(model="gemma3:1b")

@app.post("/chat")
def chat():
    data = request.json
    user_message = data.get("message", "")

    response = agent.chat(user_message)

    return jsonify({"response": response})

@app.post("/reset")
def reset():
    agent.reset_conversation()
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
