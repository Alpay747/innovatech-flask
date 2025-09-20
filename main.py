from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Innovatech Flask App</h1><p>ALB → EC2 werkt ✅</p>"

@app.route("/health")
def health():
    return "ok", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
