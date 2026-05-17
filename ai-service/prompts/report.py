from flask import Blueprint, request, jsonify
from services.groq_client import GroqClientService
from services.sanitizer import sanitize_input
from datetime import datetime

report_bp = Blueprint("report", __name__)
client = GroqClientService()


@report_bp.route('/generate-report', methods=['POST'])
def generate_report():
    data = request.json

    text = sanitize_input(data.get("text", ""))

    if not text:
        return jsonify({"error": "Invalid input"}), 400

    prompt = f"""
    Generate a professional report.

    Input:
    {text}

    Return:
    - Title
    - Summary
    - Overview
    - Recommendations
    """

    result = client.generate_response(prompt)

    return jsonify({
        "generated_at": datetime.utcnow().isoformat(),
        "data": result
    })