# Technical Documentation

## Project Overview

The AI-Powered Resume Analyzer is a full-stack web application that leverages Natural Language Processing (NLP) and Machine Learning techniques to provide comprehensive resume analysis, ATS scoring, and job matching capabilities.

## System Architecture

### High-Level Architecture

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│   Frontend  │ ──────> │   Backend    │ ──────> │  NLP Engine │
│  (React)    │ <────── │   (Flask)    │ <────── │   (spaCy)   │
└─────────────┘         └──────────────┘         └─────────────┘
      │                        │
      │                        │
      v                        v
┌─────────────┐         ┌──────────────┐
│  Tailwind   │         │  File System │
│     CSS     │         │  (Uploads)   │
└─────────────┘         └──────────────┘
```

### Component Flow

```
User Upload Resume
       │
       v
File Upload Component (React)
       │
       v
Axios HTTP Request
       │
       v
Flask API Endpoint (/api/analyze)
       │
       ├─> Resume Parser (extract text)
       │
       ├─> NLP Analyzer (spaCy analysis)
       │
       ├─> ATS Scorer (calculate compatibility)
       │
       └─> Job Matcher (if job description provided)
       │
       v
JSON Response
       │
       v
Results Visualization (React Components)
```

## Backend Architecture

### Core Modules

#### 1. Resume Parser (`services/resume_parser.py`)

**Purpose**: Extract structured data from various resume formats

**Key Methods**:
- `parse(filepath)`: Main parsing method
- `_extract_from_pdf()`: PDF text extraction using PyPDF2
- `_extract_from_docx()`: DOCX parsing using python-docx
- `_extract_contact_info()`: Regex-based contact extraction
- `_identify_sections()`: Section header detection
- `_extract_education()`: Education information extraction
- `_extract_experience()`: Work experience parsing

**Technologies**:
- PyPDF2 for PDF parsing
- python-docx for DOCX handling
- Regular expressions for pattern matching

**Data Structure**:
```python
{
    'raw_text': str,
    'contact_info': {
        'email': str,
        'phone': str,
        'linkedin': str,
        'github': str
    },
    'sections': [str],
    'education': [{degree, details}],
    'experience': [{title, dates, description}],
    'skills': [str],
    'summary': str
}
```

#### 2. NLP Analyzer (`services/nlp_analyzer.py`)

**Purpose**: Advanced natural language processing and analysis

**Key Features**:
- Skill extraction and categorization
- Action verb detection
- Named entity recognition (NER)
- Sentiment analysis
- Readability metrics
- Keyword density calculation

**spaCy Pipeline**:
```python
nlp = spacy.load('en_core_web_sm')
doc = nlp(text)
# Processes: tokenization, POS tagging, NER, dependency parsing
```

**Skill Categories**:
- Programming Languages
- Frameworks & Libraries
- Databases
- Cloud Platforms
- Development Tools
- ML/AI Technologies

**Analysis Metrics**:
```python
{
    'skills': {category: [skills]},
    'action_verbs': {verbs: [str], count: int, diversity: int},
    'entities': {organizations: [str], locations: [str], dates: [str]},
    'sentiment': {score: float, tone: str},
    'readability': {score: float, avg_sentence_length: float},
    'has_metrics': bool,
    'keyword_density': {keyword: count}
}
```

#### 3. ATS Scorer (`services/ats_scorer.py`)

**Purpose**: Calculate Applicant Tracking System compatibility

**Scoring Components**:

1. **Formatting (25%)**
   - Simplicity check
   - Special character detection
   - Whitespace analysis
   - Line length validation

2. **Keywords (30%)**
   - Skill presence
   - Action verb usage
   - Industry term detection

3. **Structure (25%)**
   - Standard sections
   - Chronological ordering
   - Contact information completeness

4. **Contact Info (10%)**
   - Email presence
   - Phone number
   - LinkedIn profile
   - Portfolio/GitHub

5. **File Format (10%)**
   - Format compatibility (PDF/DOCX)

**Score Calculation**:
```python
overall_score = sum(score[component] * weight[component])
grade = map_score_to_grade(overall_score)
```

#### 4. Job Matcher (`services/job_matcher.py`)

**Purpose**: Compare resume against job descriptions

**Matching Algorithms**:

1. **Skill Matching**
   - Direct skill comparison
   - Categorical matching
   - Score: matched_skills / total_skills

2. **Keyword Matching**
   - TF-IDF-inspired approach
   - Stop word removal
   - Keyword intersection

3. **Cosine Similarity**
   - Vector space model
   - Term frequency vectors
   - Mathematical similarity calculation

4. **Experience Matching**
   - Years of experience extraction
   - Level detection (entry/mid/senior)
   - Position count analysis

**Cosine Similarity Formula**:
```python
similarity = dot_product(vec1, vec2) / (magnitude(vec1) * magnitude(vec2))
```

**Weighted Score**:
```python
overall = (
    skill_match * 0.35 +
    keyword_match * 0.30 +
    cosine_similarity * 0.25 +
    experience_match * 0.10
)
```

## Frontend Architecture

### Component Hierarchy

```
App
├── Header
├── TabNavigation
├── FileUpload
│   ├── Dropzone
│   ├── UploadStatus
│   └── AnalyzeButton
├── AnalysisResults
│   ├── ATSScoreBadge
│   ├── ContactInfo
│   ├── ScoreBreakdown (Chart)
│   ├── SkillsDistribution (Chart)
│   ├── NLPMetrics
│   └── Suggestions
└── JobMatcher
    ├── JobDescriptionInput
    ├── MatchScore
    ├── MatchInsights
    └── Recommendations
```

### State Management

**Main App State**:
```javascript
{
  analysisResults: {
    resume_data: {...},
    nlp_analysis: {...},
    ats_score: {...},
    job_match: {...},
    suggestions: [...]
  },
  loading: boolean,
  activeTab: 'upload' | 'results' | 'matcher'
}
```

### API Integration

**Axios Configuration**:
```javascript
const API_URL = 'http://localhost:5000/api';

// File upload with FormData
const formData = new FormData();
formData.append('resume', file);

const response = await axios.post(`${API_URL}/analyze`, formData, {
  headers: {'Content-Type': 'multipart/form-data'},
  timeout: 30000
});
```

### Data Visualization

**Recharts Components**:
- BarChart for ATS breakdown
- BarChart for skills distribution
- Responsive containers for mobile compatibility

## NLP Techniques Explained

### 1. Named Entity Recognition (NER)

**Purpose**: Identify and classify named entities in text

**Entities Detected**:
- PERSON: Names of individuals
- ORG: Organizations and companies
- GPE: Geopolitical entities (locations)
- DATE: Temporal expressions

**Implementation**:
```python
doc = nlp(text)
for ent in doc.ents:
    if ent.label_ == 'ORG':
        organizations.append(ent.text)
```

### 2. Part-of-Speech (POS) Tagging

**Purpose**: Identify grammatical structure

**Use Cases**:
- Action verb detection (VERB tags)
- Noun phrase extraction (for skills)
- Sentence structure analysis

### 3. Token-Based Analysis

**Tokenization Process**:
```
Text -> Sentences -> Words -> Tokens
```

**Token Features**:
- Lemma (base form)
- POS tag
- Dependency relation
- Entity type

### 4. Similarity Metrics

**TF-IDF (Term Frequency-Inverse Document Frequency)**:
```python
tf(term) = frequency of term in document
idf(term) = log(total documents / documents containing term)
tfidf = tf * idf
```

**Cosine Similarity**:
```python
cos(θ) = (A · B) / (||A|| ||B||)
```

## Performance Optimization

### Backend Optimizations

1. **Lazy Loading**: spaCy model loaded once on startup
2. **File Cleanup**: Temporary files deleted after processing
3. **Streaming**: Large files processed in chunks
4. **Caching**: Frequently used data cached in memory

### Frontend Optimizations

1. **Code Splitting**: React lazy loading for routes
2. **Memoization**: React.memo for expensive components
3. **Debouncing**: Input debouncing for search
4. **Image Optimization**: SVG icons for scalability

## Security Considerations

### Input Validation

```python
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
```

### CORS Configuration

```python
CORS(app, origins=['http://localhost:3000'])
```

### File Security

- Secure filename handling with `secure_filename()`
- Temporary upload directory
- Automatic file cleanup
- No file execution permissions

## Testing Strategy

### Backend Tests

```python
# Unit Tests
test_resume_parser.py
test_nlp_analyzer.py
test_ats_scorer.py
test_job_matcher.py

# Integration Tests
test_api_endpoints.py
test_file_upload.py

# Run tests
pytest tests/ -v --cov=services
```

### Frontend Tests

```javascript
// Component Tests
FileUpload.test.jsx
AnalysisResults.test.jsx
JobMatcher.test.jsx

// Integration Tests
App.test.jsx

// Run tests
npm test
```

## Deployment Guide

### Production Configuration

**Backend (`gunicorn`)**:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app
```

**Frontend (Static Build)**:
```bash
npm run build
# Serve dist/ folder with nginx or similar
```

### Docker Deployment

**Dockerfile (Backend)**:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
RUN python -m spacy download en_core_web_sm
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

**Dockerfile (Frontend)**:
```dockerfile
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
```

## Performance Metrics

### Target Benchmarks

- Resume parsing: < 2 seconds
- NLP analysis: < 3 seconds
- ATS scoring: < 1 second
- Job matching: < 2 seconds
- Total analysis: < 8 seconds

### Optimization Areas

1. **Parallel Processing**: Process multiple sections concurrently
2. **Model Optimization**: Use lighter spaCy models for faster inference
3. **Caching**: Cache repeated analyses
4. **Database**: Add database for faster retrieval

## Future Enhancements

### Technical Improvements

1. **Advanced ML Models**
   - Fine-tuned transformers (BERT, RoBERTa)
   - Custom NER models for resume-specific entities
   - Deep learning for better job matching

2. **Database Integration**
   - PostgreSQL for data persistence
   - Redis for caching
   - Full-text search capabilities

3. **Microservices Architecture**
   - Separate parsing service
   - Dedicated NLP service
   - Job matching microservice

4. **Real-time Processing**
   - WebSocket connections
   - Progressive results delivery
   - Live analysis updates

## Troubleshooting Guide

### Common Issues

**Issue**: spaCy model not found
**Solution**:
```bash
python -m spacy download en_core_web_sm
```

**Issue**: CORS errors
**Solution**: Check backend CORS configuration and frontend API URL

**Issue**: Large file upload fails
**Solution**: Increase `MAX_CONTENT_LENGTH` in config

**Issue**: Slow processing
**Solution**: Check system resources, consider lighter spaCy model

## API Reference

### Endpoints Summary

| Endpoint | Method | Purpose |
|----------|--------|---------|
| /health | GET | Health check |
| /api/analyze | POST | Full resume analysis |
| /api/extract-skills | POST | Skills extraction only |
| /api/match-job | POST | Job matching |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## License

MIT License - see [LICENSE](LICENSE) file.

---

**Maintained by**: AI Resume Analyzer Team
**Last Updated**: 2024
