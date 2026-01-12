# Testing Guide - AI-Powered Resume Analyzer

## 🧪 Testing Your Installation

### Quick Test Checklist

1. **Backend Server Test**
   ```bash
   # Start the server
   cd backend
   python app.py
   
   # You should see:
   # * Running on http://0.0.0.0:5000
   ```

2. **Health Check**
   Open browser and visit: `http://localhost:5000/api/health`
   
   Expected response:
   ```json
   {
     "status": "healthy",
     "timestamp": "2024-01-09T..."
   }
   ```

3. **Frontend Access**
   Open browser and visit: `http://localhost:5000`
   
   You should see the AI-Powered Resume Analyzer interface.

## 📝 Creating a Test Resume

### Sample Resume Text (Save as test_resume.txt)

```
John Doe
john.doe@email.com | (555) 123-4567 | linkedin.com/in/johndoe | New York, NY

PROFESSIONAL SUMMARY
Experienced Software Engineer with 5+ years of expertise in full-stack development, 
machine learning, and cloud technologies. Proven track record of delivering scalable 
solutions and leading cross-functional teams.

TECHNICAL SKILLS
Programming Languages: Python, JavaScript, Java, C++, SQL
Frameworks: React, Node.js, Django, Flask, TensorFlow, PyTorch
Databases: PostgreSQL, MongoDB, Redis, MySQL
Cloud Platforms: AWS, Google Cloud, Azure
Tools: Git, Docker, Kubernetes, Jenkins, Jira

PROFESSIONAL EXPERIENCE

Senior Software Engineer
Tech Solutions Inc., New York, NY
June 2020 - Present
• Developed and deployed machine learning models that improved prediction accuracy by 35%
• Led a team of 5 engineers in building a microservices architecture
• Implemented CI/CD pipelines reducing deployment time by 60%
• Collaborated with product managers to define technical requirements

Software Engineer
Digital Innovations Corp., Boston, MA
January 2018 - May 2020
• Built RESTful APIs serving 1M+ requests daily
• Optimized database queries improving response time by 40%
• Mentored junior developers and conducted code reviews
• Developed automated testing framework increasing code coverage to 85%

EDUCATION

Bachelor of Science in Computer Science
Massachusetts Institute of Technology
Graduated: May 2017
GPA: 3.8/4.0

PROJECTS

E-Commerce Recommendation System
• Built recommendation engine using collaborative filtering and deep learning
• Technologies: Python, TensorFlow, AWS, PostgreSQL

Real-Time Chat Application
• Developed scalable chat application with 10K+ concurrent users
• Technologies: Node.js, React, WebSocket, Redis

CERTIFICATIONS
• AWS Certified Solutions Architect
• Google Cloud Professional Data Engineer
```

## 🎯 Test Scenarios

### Test 1: Resume Upload & Basic Analysis

**Steps:**
1. Open the application
2. Upload `test_resume.txt`
3. Click "Analyze Resume"

**Expected Results:**
- ✅ File uploads successfully
- ✅ ATS Score appears (should be 70-90)
- ✅ Skills are extracted and categorized
- ✅ Recommendations are displayed

**What to Check:**
- Contact info extracted correctly (email, phone, LinkedIn)
- Technical skills identified (Python, JavaScript, etc.)
- Experience entries parsed
- Education information extracted
- ATS score is reasonable

### Test 2: Job Description Matching

**Sample Job Description:**
```
We are seeking a Senior Machine Learning Engineer to join our team.

Required Skills:
- 5+ years of experience in software development
- Strong proficiency in Python and machine learning frameworks (TensorFlow, PyTorch)
- Experience with cloud platforms (AWS, GCP)
- Knowledge of RESTful APIs and microservices architecture
- Excellent problem-solving and communication skills

Preferred Skills:
- Experience with big data technologies
- Knowledge of CI/CD pipelines
- Leadership experience

Responsibilities:
- Design and implement machine learning models
- Collaborate with cross-functional teams
- Mentor junior engineers
- Optimize model performance and scalability
```

**Steps:**
1. After analyzing a resume
2. Scroll to "Job Description Matching"
3. Paste the sample job description
4. Click "Calculate Match"

**Expected Results:**
- ✅ Match score calculated (60-85% expected)
- ✅ Matched keywords displayed (Python, TensorFlow, AWS, etc.)
- ✅ Missing keywords identified
- ✅ Recommendations provided

### Test 3: Different File Formats

Test with:
- ✅ `.txt` file (plain text)
- ✅ `.pdf` file (if available)
- ✅ `.docx` file (if available)

All should extract text and analyze successfully.

### Test 4: Edge Cases

**Empty/Minimal Resume:**
Create a file with minimal content:
```
John Doe
john@email.com
```

**Expected:**
- Lower ATS score
- Recommendations to add sections
- Graceful handling, no crashes

**Very Long Resume:**
Create a resume with extensive content (5+ pages)

**Expected:**
- Processing completes
- All sections analyzed
- Performance remains acceptable

## 🔍 What to Look For

### Good Signs ✅
- Smooth file upload
- Quick analysis (< 10 seconds)
- Accurate skill extraction
- Relevant recommendations
- Appropriate match scores
- Clean, readable UI

### Potential Issues ❌
- Upload failures
- Timeout errors
- Incorrect skill detection
- Missing sections
- Poor match scores
- UI glitches

## 🐛 Common Issues & Solutions

### Issue: "Module not found" errors
**Solution:**
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### Issue: PDF extraction fails
**Solution:**
```bash
pip install PyPDF2 pdfplumber --break-system-packages
```

### Issue: CORS errors
**Solution:**
Check that Flask-CORS is installed:
```bash
pip install flask-cors
```

### Issue: Port 5000 in use
**Solution:**
Edit `backend/app.py`, change port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```
And update frontend API URL in `frontend/js/app.js`

## 📊 Expected Performance Metrics

### Analysis Speed
- Small resume (1-2 pages): < 2 seconds
- Medium resume (3-4 pages): < 5 seconds
- Large resume (5+ pages): < 10 seconds

### ATS Score Ranges
- Excellent (85-100): Well-formatted, comprehensive
- Good (70-84): Solid resume, minor improvements needed
- Fair (50-69): Missing key sections or keywords
- Poor (< 50): Major improvements required

### Match Score Ranges
- Excellent Match (80-100): Highly relevant
- Good Match (70-79): Strong fit
- Moderate Match (50-69): Some relevance
- Low Match (< 50): Limited relevance

## 🎨 UI Testing

### Visual Elements to Check
- ✅ Score circle animates smoothly
- ✅ Progress bars fill correctly
- ✅ Skill tags display properly
- ✅ Color coding makes sense
- ✅ Mobile responsive (resize browser)
- ✅ No layout breaks
- ✅ Loading spinner appears during processing

### Interaction Testing
- ✅ Drag and drop works
- ✅ File selection works
- ✅ Buttons respond to clicks
- ✅ Scrolling is smooth
- ✅ Text areas are editable
- ✅ Error messages display appropriately

## 📝 Manual Testing Checklist

### Before Demo/Presentation
- [ ] Server starts without errors
- [ ] Frontend loads correctly
- [ ] Test resume uploads successfully
- [ ] Analysis completes quickly
- [ ] All sections display data
- [ ] Job matching works
- [ ] No console errors
- [ ] Mobile view looks good
- [ ] Different file formats work
- [ ] Error handling works (try invalid file)

## 🚀 Load Testing (Optional)

For more advanced testing:

```python
# test_load.py
import requests
import time

def load_test():
    for i in range(10):
        response = requests.get('http://localhost:5000/api/health')
        print(f"Request {i+1}: {response.status_code}")
        time.sleep(0.5)

if __name__ == '__main__':
    load_test()
```

## 📈 Success Criteria

Your installation is working correctly if:

1. ✅ All API endpoints respond correctly
2. ✅ File upload and analysis complete successfully
3. ✅ Skills are extracted accurately
4. ✅ ATS scores are calculated
5. ✅ Job matching produces reasonable results
6. ✅ UI is responsive and clean
7. ✅ No critical errors in console
8. ✅ Multiple file formats supported

## 🎯 Next Steps After Testing

Once testing is complete:
1. Create your own resume and test it
2. Try different job descriptions
3. Experiment with various resume formats
4. Note any improvements you'd like to make
5. Prepare demo for portfolio/interviews

---

**Happy Testing! 🎉**

If you encounter issues not covered here, check:
- Console logs (browser and terminal)
- Network tab in browser DevTools
- Python error messages
- Requirements.txt dependencies
