from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

current_url = {"url": "https://e98a238834e6662363.gradio.live"}
SECRET = os.environ.get("UPDATE_SECRET", "changeme123")

@app.route("/get-url")
def get_url():
    return jsonify({"url": current_url["url"]})

@app.route("/update-url", methods=["POST"])
def update_url():
    data = request.json
    if data.get("secret") != SECRET:
        return jsonify({"error": "Unauthorized"}), 401
    current_url["url"] = data.get("url", "")
    print(f"URL updated: {current_url['url']}")
    return jsonify({"success": True})

@app.route("/analyze", methods=["POST"])
def analyze():
    if not current_url["url"]:
        return jsonify({"error": "Model offline"}), 503
    try:
        resp = requests.post(
            f"{current_url['url']}/run/predict",
            json=request.json,
            timeout=120
        )
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 503

@app.route("/chat", methods=["POST"])
def chat():
    if not current_url["url"]:
        return jsonify({"error": "Model offline"}), 503
    try:
        resp = requests.post(
            f"{current_url['url']}/run/predict",
            json=request.json,
            timeout=120
        )
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 503

@app.route("/status")
def status():
    return jsonify({"online": bool(current_url["url"]), "url": current_url["url"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
