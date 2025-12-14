from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

@app.get("/")
def home():
    return "Automation service running"

@app.get("/run")
def run():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    result = {
        "status": "OK",
        "message": "Automatizacija uspješno izvršena",
        "time": now
    }

    print("AUTOMATIZACIJA IZVRŠENA:", result)

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
