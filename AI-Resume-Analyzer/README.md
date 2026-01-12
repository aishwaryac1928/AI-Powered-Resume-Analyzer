# AI-Powered Resume Analyzer

A comprehensive full-stack application that uses Natural Language Processing (NLP) and Machine Learning to analyze resumes, providing detailed insights, ATS scores, and job matching capabilities.

## 🌟 Features

### Core Functionality
- **Resume Parsing**: Extract structured data from PDF, DOCX, DOC, and TXT formats
- **NLP Analysis**: Advanced text analysis using spaCy for entity recognition and keyword extraction
- **ATS Scoring**: Calculate Applicant Tracking System compatibility scores
- **Job Matching**: Compare resumes against job descriptions with similarity algorithms
- **Skill Extraction**: Automatically identify and categorize technical and soft skills
- **Actionable Suggestions**: Get personalized recommendations to improve your resume

### Analysis Features
- Contact information extraction
- Skills categorization (languages, frameworks, databases, cloud, ML/AI)
- Action verb detection and analysis
- Readability scoring
- Keyword density calculation
- Experience level matching
- Quantifiable achievements detection
- Section completeness checking

## 🏗️ Architecture

### Backend (Python/Flask)
```
backend/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── services/
│   ├── resume_parser.py  # Resume parsing from multiple formats
│   ├── nlp_analyzer.py   # NLP analysis using spaCy
│   ├── ats_scorer.py     # ATS compatibility scoring
│   └── job_matcher.py    # Job description matching
├── models/               # Data models (future)
├── api/                  # API routes (future)
└── utils/                # Utility functions
```

### Frontend (React/Vite)
```
frontend/
├── src/
│   ├── App.jsx           # Main application component
│   ├── main.jsx          # React entry point
│   ├── components/
│   │   ├── FileUpload.jsx        # File upload with drag & drop
│   │   ├── AnalysisResults.jsx   # Results visualization
│   │   └── JobMatcher.jsx        # Job matching interface
│   ├── App.css
│   └── index.css
├── public/
├── package.json
├── vite.config.js
├── tailwind.config.js
└── index.html
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download spaCy language model:
```bash
python -m spacy download en_core_web_sm
```

5. Create uploads directory:
```bash
mkdir uploads
```

6. Run the Flask server:
```bash
python app.py
```

The backend API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## 📡 API Endpoints

### Health Check
```
GET /health
```
Returns server health status.

### Analyze Resume
```
POST /api/analyze
Content-Type: multipart/form-data

Parameters:
- resume: File (PDF, DOCX, DOC, TXT)
- job_description: String (optional)

Response:
{
  "success": true,
  "resume_data": {...},
  "nlp_analysis": {...},
  "ats_score": {...},
  "job_match": {...},
  "suggestions": [...]
}
```

### Extract Skills
```
POST /api/extract-skills
Content-Type: application/json

Body:
{
  "text": "Resume text content"
}

Response:
{
  "success": true,
  "skills": {...}
}
```

### Match Job
```
POST /api/match-job
Content-Type: application/json

Body:
{
  "resume_text": "Resume content",
  "job_description": "Job description content"
}

Response:
{
  "success": true,
  "match_score": {...}
}
```

## 🧠 NLP & ML Techniques Used

### Natural Language Processing
- **spaCy**: Entity recognition, POS tagging, dependency parsing
- **Regex Patterns**: Contact information extraction, date patterns
- **TF-IDF**: Keyword importance calculation
- **Cosine Similarity**: Resume-job description matching

### Text Analysis
- Tokenization and lemmatization
- Stop word removal
- N-gram analysis
- Keyword density calculation
- Readability metrics

### Scoring Algorithms
- Weighted ATS scoring (formatting, keywords, structure, contact info)
- Multi-factor job matching (skill match, keyword overlap, experience level)
- Custom similarity algorithms for text comparison

## 📊 ATS Scoring Breakdown

The ATS score is calculated based on:
- **Formatting (25%)**: Clean, simple formatting without complex elements
- **Keywords (30%)**: Presence of relevant keywords and skills
- **Structure (25%)**: Standard sections and chronological organization
- **Contact Info (10%)**: Complete and professional contact details
- **File Format (10%)**: Optimal file format (DOCX/PDF)

## 🎯 Job Matching Algorithm

The job matching system uses:
1. **Skill Matching (35%)**: Direct skill comparison
2. **Keyword Matching (30%)**: Important term overlap
3. **Cosine Similarity (25%)**: Overall text similarity
4. **Experience Matching (10%)**: Level and years of experience

## 🔧 Configuration

### Backend Configuration
Edit `backend/config.py` to customize:
- Upload folder location
- Allowed file extensions
- Max file size
- CORS origins
- NLP model settings
- Scoring weights

### Frontend Configuration
Edit `frontend/src/components/FileUpload.jsx` to change:
- API URL
- File size limits
- Accepted file types

## 🚀 Deployment

### Backend Deployment (Production)
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend Deployment
```bash
# Build for production
npm run build

# Preview production build
npm run preview
```

## 📝 Environment Variables

Create a `.env` file in the backend directory:
```
SECRET_KEY=your-secret-key
FLASK_ENV=production
CORS_ORIGINS=https://yourdomain.com
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🎨 UI/UX Features

- Modern, responsive design with Tailwind CSS
- Drag & drop file upload
- Real-time analysis progress
- Interactive data visualizations with Recharts
- Color-coded scoring system
- Detailed breakdown of analysis results
- Mobile-friendly interface

## 🔒 Security Considerations

- File size limits to prevent DoS attacks
- File type validation
- Secure file handling with automatic cleanup
- CORS configuration for API security
- Input sanitization and validation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📈 Future Enhancements

- [ ] User authentication and resume history
- [ ] Database integration for persistent storage
- [ ] Advanced ML models for better analysis
- [ ] Resume templates and suggestions
- [ ] Export analysis reports as PDF
- [ ] Batch processing for multiple resumes
- [ ] Integration with job boards APIs
- [ ] Multi-language support
- [ ] Custom skill databases per industry
- [ ] Resume comparison feature

## 📚 Technologies Used

### Backend
- Flask - Web framework
- spaCy - NLP library
- PyPDF2 - PDF parsing
- python-docx - DOCX parsing
- scikit-learn - ML utilities
- NumPy/Pandas - Data processing

### Frontend
- React - UI framework
- Vite - Build tool
- Tailwind CSS - Styling
- Recharts - Data visualization
- Axios - HTTP client
- React Dropzone - File upload
- Lucide React - Icons

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👏 Acknowledgments

- spaCy team for the excellent NLP library
- React and Vite communities
- Tailwind CSS for the utility-first CSS framework
- All open-source contributors

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

## 🌟 Show Your Support

Give a ⭐️ if this project helped you!

---

**Built with ❤️ using Python, React, and AI/ML**
