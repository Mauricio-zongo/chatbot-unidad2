from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

# Coloca aquí tu API Key real de Groq entre las comillas
GROQ_API_KEY = "GROQ_API_KEY"

# Inicializar el cliente de Groq
client = Groq(api_key=GROQ_API_KEY)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    # Sincronizado en español: recibe 'mensaje' del HTML
    mensaje_usuario = request.json.get("mensaje")
    
    if not mensaje_usuario:
        return jsonify({"error": "No se recibió ningún mensaje"}), 400

    try:
        # Llamada a la API con un modelo gratuito, veloz y vigente
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "Eres un asistente educativo universitario."},
                {"role": "user", "content": mensaje_usuario}
            ]
        )
        # Extraer el texto de la respuesta
        bot_reply = response.choices[0].message.content
        
        # Sincronizado en español: envía 'respuesta' de vuelta al HTML
        return jsonify({"respuesta": bot_reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)