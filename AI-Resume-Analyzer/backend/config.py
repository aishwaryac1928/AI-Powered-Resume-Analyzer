"""
Configuration settings for the AI Resume Analyzer
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # File upload settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}
    
    # API settings
    API_VERSION = 'v1'
    API_PREFIX = '/api'
    
    # CORS settings
    CORS_ORIGINS = ['http://localhost:3000', 'http://localhost:5173']
    
    # NLP settings
    SPACY_MODEL = 'en_core_web_sm'
    MIN_SKILL_LENGTH = 2
    MAX_SKILL_LENGTH = 50
    
    # ATS scoring weights
    ATS_WEIGHTS = {
        'formatting': 0.25,
        'keywords': 0.30,
        'structure': 0.25,
        'contact_info': 0.10,
        'file_format': 0.10
    }
    
    # Job matching weights
    MATCH_WEIGHTS = {
        'skill_match': 0.35,
        'keyword_match': 0.30,
        'cosine_similarity': 0.25,
        'experience_match': 0.10
    }


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Override with environment variables in production
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    # Use production CORS origins
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '').split(',')


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    
    # Use separate upload folder for tests
    UPLOAD_FOLDER = 'test_uploads'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
