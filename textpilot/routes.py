import os
from flask import Blueprint, render_template, request, jsonify

from .openai_client import process_text_with_ai

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/api/process', methods=['POST'])
def api_process():
    data = request.get_json() or {}
    text = data.get('text', '').strip()
    mode = data.get('mode', 'improve')

    if not text:
        return jsonify({'error': 'Ingen text skickades.'}), 400

    result = process_text_with_ai(text, mode=mode)
    return jsonify({'result': result})
