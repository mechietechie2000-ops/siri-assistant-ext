import os
from flask import Flask, request, jsonify
import requests
import logging
# from werkzeug.middleware.proxy_fix import ProxyFix  # For handling reverse proxies
from dotenv import load_dotenv

app = Flask(__name__)
# app.wsgi_app = ProxyFix(app.wsgi_app)  # Enable proxy fix for remote IP address detection

load_dotenv() 

# Set up basic logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


OLLAMA_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("Ollama_Model", "qwen2.5:7b")
logger.info(f"Using OLLAMA_URL={OLLAMA_URL}, MODEL={MODEL}")

@app.route("/command", methods=["POST"])
def command():
    # Validate request data
    if not request.json or 'query' not in request.json:
        return jsonify({"answer": "Invalid JSON payload"}), 400

    query = request.json["query"]
    logger.info(f"Received user question: {query}")

    try:
        response = requests.post(OLLAMA_URL, json={"model": MODEL, "prompt": query, "stream": False}, timeout=60)
        if response.status_code != 200:
            return jsonify({"answer": f"Ollama API returned error: {response.content}"}), response.status_code

        result = response.json()
        answer = result.get("response", "").strip()

        logger.info(f"Generated answer for user question: {query}")
        return jsonify({
            "answer": answer
        })

    except requests.exceptions.RequestException as e:
        logger.error(f"Error calling Ollama API: {str(e)}")
        return jsonify({"answer": f"Error calling Ollama API: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
