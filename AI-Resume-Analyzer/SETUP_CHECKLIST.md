# Setup Checklist

Use this checklist to ensure you've correctly set up the AI-Powered Resume Analyzer.

## ✅ Prerequisites

- [ ] Python 3.8 or higher installed
- [ ] Node.js 16 or higher installed
- [ ] npm or yarn package manager
- [ ] Git (optional, for version control)
- [ ] Text editor or IDE (VS Code, PyCharm, etc.)

## ✅ Backend Setup

### Python Environment
- [ ] Created virtual environment (`python -m venv venv`)
- [ ] Activated virtual environment
  - Windows: `venv\Scripts\activate`
  - Mac/Linux: `source venv/bin/activate`
- [ ] Verified activation (command prompt shows `(venv)`)

### Dependencies
- [ ] Installed Python packages (`pip install -r requirements.txt`)
- [ ] Downloaded spaCy model (`python -m spacy download en_core_web_sm`)
- [ ] Verified installations (`pip list` shows flask, spacy, etc.)

### Configuration
- [ ] Created `.env` file (optional, can copy from `.env.example`)
- [ ] Created `uploads` directory (or will be auto-created)
- [ ] Reviewed `config.py` settings

### Testing Backend
- [ ] Started Flask server (`python app.py`)
- [ ] Saw message: "Running on http://127.0.0.1:5000"
- [ ] No error messages in console
- [ ] Accessed http://localhost:5000/health successfully
- [ ] Got response: `{"status": "healthy", "message": "..."}`

## ✅ Frontend Setup

### Dependencies
- [ ] Navigated to frontend directory (`cd frontend`)
- [ ] Installed npm packages (`npm install`)
- [ ] No error messages during installation
- [ ] `node_modules` directory created

### Configuration
- [ ] Reviewed `vite.config.js`
- [ ] Checked API URL in `FileUpload.jsx` and `JobMatcher.jsx`
- [ ] Verified it points to http://localhost:5000/api

### Testing Frontend
- [ ] Started dev server (`npm run dev`)
- [ ] Saw message with local URL (e.g., http://localhost:3000)
- [ ] Browser automatically opened (or manually opened URL)
- [ ] No console errors in browser
- [ ] Page loads correctly with "AI Resume Analyzer" header

## ✅ Integration Testing

### Upload Functionality
- [ ] Can see file upload area
- [ ] Can click to browse files
- [ ] Can drag & drop files
- [ ] File name appears after selection
- [ ] Can remove selected file

### Analysis Functionality
- [ ] Uploaded a test resume (PDF, DOCX, or TXT)
- [ ] Clicked "Analyze Resume" button
- [ ] Loading spinner appears
- [ ] No errors in browser console
- [ ] No errors in Flask console
- [ ] Analysis completes successfully
- [ ] Results tab becomes available
- [ ] Can view analysis results

### Results Display
- [ ] ATS score visible with grade
- [ ] Contact information displayed (if present in resume)
- [ ] Charts render correctly
- [ ] Skills are categorized and shown
- [ ] NLP metrics displayed
- [ ] Suggestions list appears

### Job Matching
- [ ] Job Matcher tab accessible after analysis
- [ ] Can paste job description
- [ ] "Calculate Match Score" button works
- [ ] Match results display
- [ ] Match percentage shown
- [ ] Insights and recommendations appear

## ✅ Common Issues Fixed

### Backend Issues
- [ ] Port 5000 not already in use
- [ ] No "ModuleNotFoundError" errors
- [ ] spaCy model downloaded successfully
- [ ] File uploads working (no permission errors)
- [ ] CORS configured correctly

### Frontend Issues
- [ ] Port 3000 accessible (or alternative port works)
- [ ] No npm dependency conflicts
- [ ] Tailwind CSS loading correctly
- [ ] API requests reaching backend
- [ ] No CORS errors in browser console

## ✅ File Structure Verification

### Backend Files Present
- [ ] app.py
- [ ] config.py
- [ ] requirements.txt
- [ ] services/__init__.py
- [ ] services/resume_parser.py
- [ ] services/nlp_analyzer.py
- [ ] services/ats_scorer.py
- [ ] services/job_matcher.py

### Frontend Files Present
- [ ] package.json
- [ ] vite.config.js
- [ ] tailwind.config.js
- [ ] index.html
- [ ] src/App.jsx
- [ ] src/main.jsx
- [ ] src/components/FileUpload.jsx
- [ ] src/components/AnalysisResults.jsx
- [ ] src/components/JobMatcher.jsx

### Documentation Files Present
- [ ] README.md
- [ ] QUICKSTART.md
- [ ] TECHNICAL.md
- [ ] PROJECT_SUMMARY.md
- [ ] LICENSE
- [ ] .gitignore

## ✅ Feature Testing

### Resume Parser
- [ ] PDF upload works
- [ ] DOCX upload works
- [ ] TXT upload works
- [ ] Contact info extracted correctly
- [ ] Skills identified
- [ ] Experience sections found

### NLP Analyzer
- [ ] Skills categorized correctly
- [ ] Action verbs detected
- [ ] Readability score calculated
- [ ] Keyword density shown

### ATS Scorer
- [ ] Score between 0-100 displayed
- [ ] Grade (A-F) assigned
- [ ] Breakdown chart shows all categories
- [ ] Recommendations provided

### Job Matcher
- [ ] Can input job description
- [ ] Match score calculated
- [ ] Match level displayed
- [ ] Missing keywords identified
- [ ] Recommendations given

## ✅ Optional Enhancements

### Backend
- [ ] Set up environment variables in .env
- [ ] Configured logging
- [ ] Added rate limiting (future)
- [ ] Implemented caching (future)

### Frontend
- [ ] Customized color scheme
- [ ] Added animations
- [ ] Improved error messages
- [ ] Added loading skeletons

## 📝 Troubleshooting References

If you encounter issues:

1. **Backend not starting**: Check QUICKSTART.md "Backend Issues" section
2. **Frontend errors**: Check QUICKSTART.md "Frontend Issues" section
3. **spaCy errors**: Ensure model downloaded with `python -m spacy download en_core_web_sm`
4. **CORS errors**: Verify backend CORS settings and frontend API URL
5. **File upload fails**: Check file size (<16MB) and format (PDF/DOCX/TXT)

## 🎉 All Set!

Once all items are checked:
- ✅ Your environment is correctly set up
- ✅ Backend is running properly
- ✅ Frontend is accessible
- ✅ Integration is working
- ✅ Ready to analyze resumes!

## 📚 Next Steps

1. Read README.md for full documentation
2. Review TECHNICAL.md for architecture details
3. Check PROJECT_SUMMARY.md for overview
4. Start analyzing real resumes!
5. Customize for your needs

## 💡 Quick Commands Reference

### Backend
```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
python app.py
```

### Frontend
```bash
cd frontend
npm run dev
```

### Testing
```bash
# Backend
cd backend
pytest tests/

# Frontend
cd frontend
npm test
```

## 🆘 Need Help?

- [ ] Checked all documentation files
- [ ] Reviewed error messages carefully
- [ ] Searched for similar issues online
- [ ] Ready to open an issue if needed

---

**Happy analyzing!** 🚀
