# Quick Start Guide

## 🚀 Get Up and Running in 5 Minutes

### Step 1: Backend Setup (3 minutes)

Open a terminal and navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Download the NLP model:
```bash
python -m spacy download en_core_web_sm
```

Start the backend server:
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### Step 2: Frontend Setup (2 minutes)

Open a **new terminal** and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Start the development server:
```bash
npm run dev
```

The app will open at `http://localhost:3000`

### Step 3: Test the Application

1. Upload a resume (PDF, DOCX, or TXT)
2. Click "Analyze Resume"
3. View your results in the Analysis tab
4. Try the Job Matcher with a job description

## 🎯 First-Time Tips

### Sample Resume
If you don't have a resume handy, create a simple text file with:
```
John Doe
Email: john@example.com
Phone: (555) 123-4567

Professional Summary
Experienced software developer with 5 years in full-stack development.

Skills
Python, JavaScript, React, Node.js, SQL, AWS

Experience
Senior Developer | Tech Corp | 2020-Present
- Developed web applications using React and Node.js
- Improved system performance by 30%
- Led a team of 5 developers

Education
Bachelor of Science in Computer Science
University of Technology | 2015-2019
```

### Sample Job Description
For the Job Matcher, try this sample:
```
We are seeking a Full Stack Developer with 3+ years of experience.

Required Skills:
- Python and JavaScript
- React and Node.js
- SQL databases
- AWS or cloud platforms
- Team leadership experience

Responsibilities:
- Develop and maintain web applications
- Collaborate with cross-functional teams
- Optimize application performance
```

## 🔧 Troubleshooting

### Backend Issues

**Error: No module named 'flask'**
```bash
pip install -r requirements.txt
```

**Error: No module named 'spacy'**
```bash
pip install spacy
python -m spacy download en_core_web_sm
```

**Port 5000 already in use:**
Edit `backend/app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Frontend Issues

**Error: Cannot find module**
```bash
npm install
```

**Port 3000 already in use:**
The Vite dev server will automatically use the next available port.

**CORS errors:**
Make sure the backend is running on `http://localhost:5000`

## 📊 What You Can Do

### 1. Resume Analysis
- Upload any resume format
- Get instant ATS score
- See detailed breakdowns
- View skill categorization
- Get improvement suggestions

### 2. Job Matching
- Paste a job description
- See how well your resume matches
- Identify missing keywords
- Get tailored recommendations

### 3. Skills Analysis
- Automatically extracted skills
- Categorized by type
- Action verbs usage
- Readability metrics

## 🎨 Customization

### Change API URL
Edit `frontend/src/components/FileUpload.jsx` and `JobMatcher.jsx`:
```javascript
const API_URL = 'http://your-backend-url:5000/api';
```

### Adjust Scoring Weights
Edit `backend/config.py`:
```python
ATS_WEIGHTS = {
    'formatting': 0.25,
    'keywords': 0.30,
    'structure': 0.25,
    'contact_info': 0.10,
    'file_format': 0.10
}
```

## 📚 Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Explore the codebase to understand the architecture
3. Try customizing the analysis parameters
4. Add your own skills database
5. Contribute improvements!

## 💡 Pro Tips

1. **Better Results**: The more detailed your resume, the better the analysis
2. **Keywords Matter**: Use industry-standard terms and technologies
3. **Quantify Everything**: Numbers and metrics significantly improve scores
4. **Job Matching**: Always tailor your resume for specific job descriptions
5. **ATS Optimization**: Keep formatting simple and use standard section headings

## 🤝 Need Help?

- Check the [README.md](README.md) for detailed documentation
- Open an issue on GitHub
- Review the code comments for insights

Happy analyzing! 🎉
