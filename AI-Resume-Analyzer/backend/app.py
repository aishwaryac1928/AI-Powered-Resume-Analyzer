"""
AI-Powered Resume Analyzer - Main Application
Flask-based REST API for resume analysis using NLP
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
from services.resume_parser import ResumeParser
from services.nlp_analyzer import NLPAnalyzer
from services.job_matcher import JobMatcher
from services.ats_scorer import ATSScorer

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize services
resume_parser = ResumeParser()
nlp_analyzer = NLPAnalyzer()
job_matcher = JobMatcher()
ats_scorer = ATSScorer()


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'AI Resume Analyzer API is running'
    }), 200


@app.route('/api/analyze', methods=['POST'])
def analyze_resume():
    """
    Main endpoint to analyze a resume
    Accepts: multipart/form-data with 'resume' file
    Optional: 'job_description' text field
    """
    try:
        # Check if file is present
        if 'resume' not in request.files:
            return jsonify({'error': 'No resume file provided'}), 400
        
        file = request.files['resume']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PDF, DOCX, DOC, TXT'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse resume
        parsed_data = resume_parser.parse(filepath)
        
        # Perform NLP analysis
        nlp_results = nlp_analyzer.analyze(parsed_data)
        
        # Calculate ATS score
        ats_score = ats_scorer.calculate_score(parsed_data)
        
        # Job matching (if job description provided)
        job_description = request.form.get('job_description', '')
        match_results = None
        if job_description:
            match_results = job_matcher.match(parsed_data, job_description)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        # Prepare response
        response = {
            'success': True,
            'resume_data': parsed_data,
            'nlp_analysis': nlp_results,
            'ats_score': ats_score,
            'job_match': match_results,
            'suggestions': generate_suggestions(parsed_data, nlp_results, ats_score)
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/extract-skills', methods=['POST'])
def extract_skills():
    """Extract skills from resume text"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        skills = nlp_analyzer.extract_skills(text)
        
        return jsonify({
            'success': True,
            'skills': skills
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/match-job', methods=['POST'])
def match_job():
    """Match resume against job description"""
    try:
        data = request.get_json()
        resume_text = data.get('resume_text', '')
        job_description = data.get('job_description', '')
        
        if not resume_text or not job_description:
            return jsonify({'error': 'Resume text and job description required'}), 400
        
        match_score = job_matcher.calculate_match_score(resume_text, job_description)
        
        return jsonify({
            'success': True,
            'match_score': match_score
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


def generate_suggestions(parsed_data, nlp_results, ats_score):
    """Generate improvement suggestions based on analysis"""
    suggestions = []
    
    # Check for missing sections
    if not parsed_data.get('summary'):
        suggestions.append({
            'category': 'Structure',
            'priority': 'high',
            'message': 'Add a professional summary at the top of your resume'
        })
    
    if not parsed_data.get('skills'):
        suggestions.append({
            'category': 'Content',
            'priority': 'high',
            'message': 'Include a dedicated skills section to highlight your abilities'
        })
    
    # ATS score suggestions
    if ats_score['score'] < 70:
        suggestions.append({
            'category': 'ATS Optimization',
            'priority': 'high',
            'message': 'Your resume may not pass ATS filters. Use standard section headings and include more relevant keywords'
        })
    
    # Skills density
    skill_count = len(nlp_results.get('skills', []))
    if skill_count < 10:
        suggestions.append({
            'category': 'Skills',
            'priority': 'medium',
            'message': f'Consider adding more relevant skills (currently: {skill_count})'
        })
    
    # Experience quantification
    if nlp_results.get('has_metrics') == False:
        suggestions.append({
            'category': 'Impact',
            'priority': 'high',
            'message': 'Add quantifiable achievements (numbers, percentages, metrics) to demonstrate impact'
        })
    
    return suggestions


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
