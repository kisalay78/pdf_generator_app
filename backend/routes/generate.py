from flask import Blueprint, request, jsonify
from pdf_reader import extract_text
from ai_generator import generate_questions

generate_bp = Blueprint('generate', __name__)

@generate_bp.route('/generate', methods=['POST'])
def generate():
    data = request.json
    
    pdf_path = data.get("pdf_url")

    text = extract_text(pdf_path)

    questions = generate_questions(text)

    return jsonify({
        "message": "Questions generated",
        "questions": questions
    })