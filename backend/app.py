try:
    from flask import Flask, jsonify
except ImportError as e:
    raise ImportError("Flask is not installed. Please install it with: pip install flask") from e
import os
import socket
from datetime import datetime, timezone

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "secure-airgap-backend")
APP_VERSION = os.getenv("APP_VERSION", "v1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")


@app.route("/")
def root():
    return jsonify({
        "message": "Secure Air-Gap Kubernetes Delivery Backend",
        "app": APP_NAME,
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "hostname": socket.gethostname()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": APP_NAME,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/version")
def version():
    return jsonify({
        "app": APP_NAME,
        "version": APP_VERSION,
        "environment": ENVIRONMENT
    })


@app.route("/api/status")
def api_status():
    return jsonify({
        "backend": "running",
        "database": "not_connected_yet",
        "kubernetes": "not_deployed_yet",
        "airgap_mode": False
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)