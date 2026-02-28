# app/routes/__init__.py
from flask import Blueprint, jsonify
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route("/", methods=["GET"])
def index():
    return jsonify({
        "mensaje": "🛒 Bienvenido a TechStore API",
        "version": "1.0.0",
        "documentacion": "http://localhost:5000/docs/"
    })

@main_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"estado": "OK", "timestamp": datetime.now().isoformat()}), 200
