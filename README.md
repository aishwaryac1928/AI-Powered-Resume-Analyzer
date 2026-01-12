# 🎯 AI-Powered Resume Analyzer

An intelligent resume analysis tool powered by Natural Language Processing (NLP) that helps job seekers optimize their resumes for Applicant Tracking Systems (ATS) and specific job descriptions.

## ✨ Features

### 🔍 Intelligent Resume Parsing
- Extract structured information from resumes (PDF, DOCX, TXT)
- Identify contact information, education, work experience, and skills
- Calculate total years of experience
- Detect professional summary sections

### 💼 Advanced Skill Extraction
- Extract technical skills (programming languages, frameworks, databases)
- Identify soft skills and domain expertise
- Categorize skills by type (cloud platforms, tools, etc.)
- Calculate skill density metrics

### 📊 ATS Compatibility Scoring
- Comprehensive ATS score (0-100)
- Category-wise breakdown:
  - Contact Information (15%)
  - Formatting (20%)
  - Keywords (25%)
  - Sections (15%)
  - Experience (15%)
  - Skills (10%)
- Grade assignment (A+ to D)
- Pass/fail determination (70+ passes)

### 🎯 Job Description Matching
- Calculate similarity between resume and job description
- Multiple matching algorithms:
  - Cosine similarity
  - Jaccard similarity
  - Keyword matching
- Identify matched and missing keywords
- Extract job requirements
- Match level classification (Excellent/Good/Moderate/Low)

### 💡 Smart Recommendations
- Actionable suggestions to improve ATS score
- Keyword optimization tips
- Formatting recommendations
- Section completeness checks

## 🏗️ Project Structure

```
AI-Powered-Resume-Analyzer/
├── backend/
│   ├── app.py                      # Flask application
│   ├── nlp_engine/
│   │   ├── __init__.py
│   │   ├── resume_parser.py        # Resume parsing logic
│   │   ├── skill_extractor.py      # Skill extraction
│   │   ├── job_matcher.py          # Job matching algorithms
│   │   └── ats_scorer.py           # ATS scoring system
│   └── utils/
│       ├── __init__.py
│       ├── pdf_extractor.py        # Document text extraction
│       └── file_handler.py         # File operations
├── frontend/
│   ├── index.html                  # Main UI
│   ├── css/
│   │   └── style.css               # Styling
│   └── js/
│       └── app.js                  # Frontend logic
├── data/
│   ├── uploads/                    # Uploaded resumes
│   └── results/                    # Analysis results
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Step 1: Clone or Navigate to Project
```bash
cd "C:\Users\aishwaryac\dev\new project"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### Step 5: Start the Backend Server
```bash
cd backend
python app.py
```

The server will start at `http://localhost:5000`

### Step 6: Open the Frontend
Open your web browser and navigate to:
```
http://localhost:5000
```

## 📖 Usage Guide

### 1. Upload Resume
- Click on the upload area or drag and drop your resume
- Supported formats: PDF, DOCX, TXT
- Maximum file size: 16MB

### 2. Analyze Resume
- Click the "Analyze Resume" button
- Wait for the NLP analysis to complete
- View your ATS score and breakdown

### 3. Review Results
- **ATS Score**: Overall compatibility score (0-100)
- **Category Scores**: Detailed breakdown by category
- **Skills Detected**: All extracted technical and soft skills
- **Recommendations**: Actionable tips to improve your resume

### 4. Match with Job Description
- Scroll to the Job Matching section
- Paste the job description you're interested in
- Click "Calculate Match"
- Review match score and recommendations

## 🧠 NLP Techniques Used

### Text Processing
- Tokenization and normalization
- Stop word removal
- Named Entity Recognition (NER)
- Pattern matching with regex

### Similarity Algorithms
- **Cosine Similarity**: Vector-based similarity using TF-IDF
- **Jaccard Similarity**: Set-based similarity coefficient
- **Keyword Matching**: Frequency-weighted matching

### Information Extraction
- Contact information extraction (email, phone, LinkedIn, GitHub)
- Date and duration parsing
- Section identification
- Skill categorization

## 🎨 Key Highlights for Portfolio

### Technical Skills Demonstrated
- **NLP & Text Processing**: spaCy, NLTK techniques
- **Backend Development**: Flask, RESTful API design
- **Frontend Development**: Vanilla JavaScript, CSS3
- **Algorithm Design**: Custom similarity algorithms
- **File Processing**: Multi-format document handling (PDF, DOCX)
- **Data Structures**: Efficient data organization and retrieval

### Software Engineering Practices
- Modular architecture with clear separation of concerns
- Clean, documented code
- RESTful API design
- Error handling and validation
- Responsive UI design

### Problem-Solving Approach
- Identified real-world problem (ATS optimization)
- Designed comprehensive solution
- Implemented multiple NLP techniques
- Created user-friendly interface

## 📊 API Endpoints

### Health Check
```
GET /api/health
```

### Upload Resume
```
POST /api/upload
Body: multipart/form-data with 'resume' file
```

### Analyze Resume
```
POST /api/analyze
Body: { "filename": "resume.pdf" }
```

### Match with Job
```
POST /api/match
Body: { 
  "filename": "resume.pdf",
  "job_description": "Job description text..."
}
```

### Get All Skills
```
GET /api/skills
```

## 🔧 Configuration

### Modifying Skill Database
Edit `backend/nlp_engine/skill_extractor.py`:
- Add skills to `_load_technical_skills()`
- Add soft skills to `_load_soft_skills()`
- Add tools to `_load_tools_frameworks()`

### Adjusting ATS Weights
Edit `backend/nlp_engine/ats_scorer.py`:
- Modify `self.weights` in `__init__()` method

### Customizing Match Algorithms
Edit `backend/nlp_engine/job_matcher.py`:
- Adjust weights in the `match()` method

### Frontend 

![alt text](<output/Screenshot (730).png>)

![alt text](<output/Screenshot (731).png>)

![alt text](<output/Screenshot (732).png>)

![alt text](<output/Screenshot (733).png>)

## 🐛 Troubleshooting

### "spaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### "Module not found" errors
```bash
pip install -r requirements.txt --upgrade
```

### PDF extraction issues
Install alternative PDF library:
```bash
pip install pdfplumber --break-system-packages
```

### Port already in use
Change port in `backend/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 🚀 Future Enhancements

- [ ] Add user authentication and profile management
- [ ] Store analysis history in database
- [ ] Generate visual reports (PDF export)
- [ ] Add more NLP models (BERT, GPT)
- [ ] Implement resume template suggestions
- [ ] Add multi-language support
- [ ] Create browser extension
- [ ] Add AI-powered resume rewriting suggestions

## 📝 License

This project is created for educational and portfolio purposes.

## 🤝 Contributing

This is a portfolio project. Feel free to fork and adapt for your own use!

## 📧 Contact

For questions or feedback about this project, please reach out through your preferred platform.

---

**Built with ❤️ using Python, Flask, spaCy, and Modern Web Technologies**
