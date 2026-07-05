from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

@app.route("/command", methods=["POST"])
def command():

    data = request.json or {}
    query = data.get("query", "")

    payload = {
        "model": MODEL,
        "prompt": query,
        "stream": False
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=60)
        r.raise_for_status()
        result = r.json()

        answer = result.get("response", "").strip()

        return jsonify({
            "answer": answer
        })

    except Exception as e:
        return jsonify({
            "answer": f"Error calling Ollama: {str(e)}"
        })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)