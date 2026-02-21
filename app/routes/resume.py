import os
from flask import Blueprint, request, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
from app.services.gemini_service import analyze_resume_text
# For simplicity, assuming PyPDF2 is installed to extract text from PDFs
import PyPDF2

resume_bp = Blueprint('resume', __name__)

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text(file_path):
    text = ""
    if file_path.endswith('.pdf'):
        try:
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text()
        except Exception as e:
            text = f"Error reading PDF: {e}"
    else:
        # Fallback for text files
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        except:
             text = "Could not read file content."
    return text

@resume_bp.route('/resume', methods=['GET', 'POST'])
def resume():
    if request.method == 'POST':
        if 'resume_file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['resume_file']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            upload_path = os.path.join(os.getcwd(), 'app/static/uploads', filename)
            
            # Ensure folder exists
            os.makedirs(os.path.dirname(upload_path), exist_ok=True)
            
            file.save(upload_path)
            
            # Extract text and analyze
            resume_text = extract_text(upload_path)
            analysis = analyze_resume_text(resume_text)
            
            return render_template('resume_result.html', analysis=analysis)
            
    return render_template('resume.html')
