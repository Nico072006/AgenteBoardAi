from flask import Flask, request, jsonify
from flask_cors import CORS
from agente import Agente

app = Flask(__name__)
CORS(app)

# Modelo inicial
agent = Agente(model="gemma3:1b")


# ------------------------------
# ENDPOINT: Chat
# ------------------------------
@app.post("/chat")
def chat():
    try:
        data = request.json
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Mensaje vacío"}), 400

        response = agent.chat(user_message)
        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"error": f"Error en /chat: {str(e)}"}), 500


# ------------------------------
# ENDPOINT: Reset
# ------------------------------
@app.post("/reset")
def reset():
    try:
        agent.reset_conversation()
        return jsonify({"status": "reset"})
    except Exception as e:
        return jsonify({"error": f"Error en /reset: {str(e)}"}), 500


# ------------------------------
# ENDPOINT: Proponer Tema
# ------------------------------
@app.get("/proponer")
def proponer():
    try:
        topic = agent.propose_topic()
        return jsonify({"topic": topic})
    except Exception as e:
        return jsonify({"error": f"Error en /proponer: {str(e)}"}), 500


# ------------------------------
# ENDPOINT: Resumen
# ------------------------------
@app.get("/resumen")
def resumen():
    try:
        summary = agent.get_conversation_summary()
        return jsonify({"summary": summary})
    except Exception as e:
        return jsonify({"error": f"Error en /resumen: {str(e)}"}), 500


# ------------------------------
# ENDPOINT: Cambiar de Modelo (ej: deepseek-r1)
# ------------------------------
@app.post("/modelo")
def cambiar_modelo():
    try:
        data = request.json
        nuevo_modelo = data.get("model", "").strip()

        if not nuevo_modelo:
            return jsonify({"error": "Modelo no enviado"}), 400

        # Cambiar el modelo en el agente
        agent.model = nuevo_modelo

        return jsonify({"status": "ok", "model": nuevo_modelo})

    except Exception as e:
        return jsonify({"error": f"Error en /modelo: {str(e)}"}), 500


# ------------------------------
# RUN SERVER
# ------------------------------
if __name__ == "__main__":
    app.run(port=5000, debug=True)
