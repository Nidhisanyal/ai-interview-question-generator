import os
import json
from flask import Flask, request, jsonify, send_from_directory

# Project root (where this script lives)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app = Flask(__name__, static_folder=BASE_DIR, static_url_path='')

# Serve the main page
@app.route('/')
def serve_index():
    return send_from_directory(BASE_DIR, 'index.html')

# Serve static assets (CSS, JS, images, etc.)
@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(BASE_DIR, filename)

def load_resume(resume_text: str = None):
    """Parse resume data.
    If ``resume_text`` is provided, treat it as raw text; otherwise use a sample resume.
    """
    if resume_text:
        temp_path = os.path.join(BASE_DIR, 'temp_resume.txt')
        with open(temp_path, 'w', encoding='utf-8') as f:
            f.write(resume_text)
        from resume_parser import parse_resume
        data = parse_resume(temp_path)
        os.remove(temp_path)
        return data
    # Default sample resume (software engineer example)
    sample_path = os.path.abspath(os.path.join(BASE_DIR, '..', 'apps', 'sample_resumes', 'sample_software_eng.txt'))
    from resume_parser import parse_resume
    return parse_resume(sample_path)

# API endpoint – supports GET (quick demo) and POST (real uploads)
@app.route('/generate', methods=['GET', 'POST'])
def generate():
    role = request.values.get('role', 'Software Engineer')
    resume_text = request.values.get('resume')
    try:
        resume_data = load_resume(resume_text)
        from question_generator import generate_questions
        difficulty = request.values.get('difficulty', 'medium')
        questions = generate_questions(resume_data, role, difficulty)
        return jsonify({"role": role, "questions": questions})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
