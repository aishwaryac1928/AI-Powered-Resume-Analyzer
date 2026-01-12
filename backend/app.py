"""
AI-Powered Resume Analyzer - Main Application
Flask backend for resume analysis and job matching
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime

from nlp_engine.resume_parser import ResumeParser
from nlp_engine.skill_extractor import SkillExtractor
from nlp_engine.job_matcher import JobMatcher
from nlp_engine.ats_scorer import ATSScorer
from utils.file_handler import FileHandler
from utils.pdf_extractor import PDFExtractor

app = Flask(__name__)
CORS(app)

# Configuration
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'uploads')
app.config['RESULTS_FOLDER'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'results')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx', 'txt'}

# Ensure directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESULTS_FOLDER'], exist_ok=True)

# Initialize NLP components
resume_parser = ResumeParser()
skill_extractor = SkillExtractor()
job_matcher = JobMatcher()
ats_scorer = ATSScorer()
file_handler = FileHandler()
pdf_extractor = PDFExtractor()


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    """Serve the main page"""
    return send_from_directory('../frontend', 'index.html')


@app.route('/css/<path:filename>')
def serve_css(filename):
    """Serve CSS files"""
    return send_from_directory('../frontend/css', filename)


@app.route('/js/<path:filename>')
def serve_js(filename):
    """Serve JavaScript files"""
    return send_from_directory('../frontend/js', filename)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})


@app.route('/api/upload', methods=['POST'])
def upload_resume():
    """Upload and parse resume"""
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No resume file provided'}), 400
        
        file = request.files['resume']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PDF, DOCX, TXT'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Extract text from file
        text = pdf_extractor.extract_text(filepath)
        
        if not text or len(text.strip()) < 50:
            return jsonify({'error': 'Could not extract sufficient text from resume'}), 400
        
        return jsonify({
            'success': True,
            'filename': unique_filename,
            'text_length': len(text),
            'message': 'Resume uploaded successfully'
        })
    
    except Exception as e:
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500


@app.route('/api/analyze', methods=['POST'])
def analyze_resume():
    """Analyze resume and extract information"""
    try:
        data = request.get_json()
        filename = data.get('filename')
        
        if not filename:
            return jsonify({'error': 'Filename not provided'}), 400
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        # Extract text
        text = pdf_extractor.extract_text(filepath)
        
        # Parse resume
        parsed_data = resume_parser.parse(text)
        
        # Extract skills
        skills = skill_extractor.extract_skills(text)
        
        # Calculate ATS score
        ats_score = ats_scorer.calculate_score(parsed_data, skills)
        
        # Generate recommendations
        recommendations = ats_scorer.generate_recommendations(parsed_data, skills)
        
        result = {
            'parsed_data': parsed_data,
            'skills': skills,
            'ats_score': ats_score,
            'recommendations': recommendations,
            'analyzed_at': datetime.now().isoformat()
        }
        
        # Save results
        result_filename = f"{filename.rsplit('.', 1)[0]}_analysis.json"
        result_filepath = os.path.join(app.config['RESULTS_FOLDER'], result_filename)
        with open(result_filepath, 'w') as f:
            json.dump(result, f, indent=2)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


@app.route('/api/match', methods=['POST'])
def match_job():
    """Match resume with job description"""
    try:
        data = request.get_json()
        filename = data.get('filename')
        job_description = data.get('job_description')
        
        if not filename or not job_description:
            return jsonify({'error': 'Filename and job description required'}), 400
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if not os.path.exists(filepath):
            return jsonify({'error': 'Resume file not found'}), 404
        
        # Extract resume text
        resume_text = pdf_extractor.extract_text(filepath)
        
        # Match resume with job description
        match_result = job_matcher.match(resume_text, job_description)
        
        return jsonify(match_result)
    
    except Exception as e:
        return jsonify({'error': f'Matching failed: {str(e)}'}), 500


@app.route('/api/skills', methods=['GET'])
def get_all_skills():
    """Get list of all tracked skills"""
    try:
        all_skills = skill_extractor.get_all_skills()
        return jsonify({'skills': all_skills})
    
    except Exception as e:
        return jsonify({'error': f'Failed to retrieve skills: {str(e)}'}), 500


if __name__ == '__main__':
    print("Starting AI-Powered Resume Analyzer...")
    print(f"Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"Results folder: {app.config['RESULTS_FOLDER']}")
    app.run(debug=True, host='0.0.0.0', port=5000)
