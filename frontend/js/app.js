// AI-Powered Resume Analyzer - Frontend JavaScript

const API_BASE_URL = 'http://localhost:5000/api';

let currentFilename = null;

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const fileInfo = document.getElementById('fileInfo');
const analyzeBtn = document.getElementById('analyzeBtn');
const resultsSection = document.getElementById('resultsSection');
const matchingSection = document.getElementById('matchingSection');
const loadingOverlay = document.getElementById('loadingOverlay');
const matchBtn = document.getElementById('matchBtn');
const jobDescription = document.getElementById('jobDescription');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    checkServerHealth();
});

function setupEventListeners() {
    // Upload area click
    uploadArea.addEventListener('click', () => fileInput.click());
    
    // File input change
    fileInput.addEventListener('change', handleFileSelect);
    
    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });
    
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('dragover');
    });
    
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            handleFileSelect();
        }
    });
    
    // Analyze button
    analyzeBtn.addEventListener('click', analyzeResume);
    
    // Match button
    matchBtn.addEventListener('click', matchWithJob);
}

async function checkServerHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (response.ok) {
            console.log('Server is healthy');
        }
    } catch (error) {
        console.error('Server is not running:', error);
        alert('Backend server is not running. Please start the Flask server.');
    }
}

function handleFileSelect() {
    const file = fileInput.files[0];
    
    if (!file) return;
    
    // Validate file type
    const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
    if (!validTypes.includes(file.type) && !file.name.match(/\.(pdf|docx|txt)$/i)) {
        alert('Please upload a PDF, DOCX, or TXT file');
        return;
    }
    
    // Validate file size (16MB)
    if (file.size > 16 * 1024 * 1024) {
        alert('File size must be less than 16MB');
        return;
    }
    
    // Show file info
    fileInfo.innerHTML = `
        <strong>📄 Selected:</strong> ${file.name} (${formatFileSize(file.size)})
    `;
    fileInfo.classList.remove('hidden');
    analyzeBtn.classList.remove('hidden');
    
    // Upload file
    uploadFile(file);
}

async function uploadFile(file) {
    showLoading('Uploading resume...');
    
    const formData = new FormData();
    formData.append('resume', file);
    
    try {
        const response = await fetch(`${API_BASE_URL}/upload`, {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (response.ok) {
            currentFilename = data.filename;
            console.log('File uploaded successfully:', currentFilename);
        } else {
            throw new Error(data.error || 'Upload failed');
        }
    } catch (error) {
        console.error('Upload error:', error);
        alert('Failed to upload file: ' + error.message);
    } finally {
        hideLoading();
    }
}

async function analyzeResume() {
    if (!currentFilename) {
        alert('Please upload a resume first');
        return;
    }
    
    showLoading('Analyzing resume with NLP...');
    
    try {
        const response = await fetch(`${API_BASE_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ filename: currentFilename })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayResults(data);
            resultsSection.classList.remove('hidden');
            matchingSection.classList.remove('hidden');
            
            // Scroll to results
            resultsSection.scrollIntoView({ behavior: 'smooth' });
        } else {
            throw new Error(data.error || 'Analysis failed');
        }
    } catch (error) {
        console.error('Analysis error:', error);
        alert('Failed to analyze resume: ' + error.message);
    } finally {
        hideLoading();
    }
}

function displayResults(data) {
    // Display ATS Score
    const score = data.ats_score.total_score;
    const grade = data.ats_score.grade;
    
    document.getElementById('scoreNumber').textContent = score;
    document.getElementById('scoreGrade').textContent = grade;
    
    // Animate score circle
    const circumference = 2 * Math.PI * 90;
    const offset = circumference - (score / 100) * circumference;
    const scoreCircle = document.getElementById('scoreCircle');
    scoreCircle.style.strokeDashoffset = offset;
    
    // Change color based on score
    if (score >= 80) {
        scoreCircle.style.stroke = '#10b981';
    } else if (score >= 60) {
        scoreCircle.style.stroke = '#f59e0b';
    } else {
        scoreCircle.style.stroke = '#ef4444';
    }
    
    // Display score breakdown
    displayScoreBreakdown(data.ats_score.category_scores);
    
    // Display skills
    displaySkills(data.skills);
    
    // Display recommendations
    displayRecommendations(data.recommendations);
}

function displayScoreBreakdown(categoryScores) {
    const breakdown = document.getElementById('scoreBreakdown');
    breakdown.innerHTML = '';
    
    const categories = {
        'contact_info': 'Contact Information',
        'formatting': 'Formatting',
        'keywords': 'Keywords',
        'sections': 'Sections',
        'experience': 'Experience',
        'skills': 'Skills'
    };
    
    for (const [key, value] of Object.entries(categoryScores)) {
        const item = document.createElement('div');
        item.className = 'score-item';
        item.innerHTML = `
            <div class="score-item-header">
                <span class="score-item-name">${categories[key]}</span>
                <span class="score-item-value">${value}</span>
            </div>
            <div class="score-bar">
                <div class="score-bar-fill" style="width: ${value}%"></div>
            </div>
        `;
        breakdown.appendChild(item);
    }
}

function displaySkills(skills) {
    const skillsDisplay = document.getElementById('skillsDisplay');
    skillsDisplay.innerHTML = '';
    
    const categories = [
        { key: 'programming_languages', title: 'Programming Languages', icon: '💻' },
        { key: 'frameworks', title: 'Frameworks & Libraries', icon: '🛠️' },
        { key: 'databases', title: 'Databases', icon: '🗄️' },
        { key: 'cloud_platforms', title: 'Cloud Platforms', icon: '☁️' },
        { key: 'tools', title: 'Tools', icon: '🔧' },
        { key: 'soft_skills', title: 'Soft Skills', icon: '🤝' },
        { key: 'domains', title: 'Domain Expertise', icon: '🎯' }
    ];
    
    categories.forEach(category => {
        const skillList = skills[category.key];
        
        if (skillList && skillList.length > 0) {
            const categoryDiv = document.createElement('div');
            categoryDiv.className = 'skills-category';
            
            categoryDiv.innerHTML = `
                <h4>${category.icon} ${category.title} (${skillList.length})</h4>
                <div class="skills-tags">
                    ${skillList.map(skill => `<span class="skill-tag">${skill}</span>`).join('')}
                </div>
            `;
            
            skillsDisplay.appendChild(categoryDiv);
        }
    });
}

function displayRecommendations(recommendations) {
    const list = document.getElementById('recommendationsList');
    list.innerHTML = '';
    
    recommendations.forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        list.appendChild(li);
    });
}

async function matchWithJob() {
    if (!currentFilename) {
        alert('Please upload and analyze a resume first');
        return;
    }
    
    const jobDesc = jobDescription.value.trim();
    
    if (!jobDesc) {
        alert('Please paste a job description');
        return;
    }
    
    showLoading('Matching resume with job description...');
    
    try {
        const response = await fetch(`${API_BASE_URL}/match`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                filename: currentFilename,
                job_description: jobDesc
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayMatchResults(data);
            document.getElementById('matchResults').classList.remove('hidden');
        } else {
            throw new Error(data.error || 'Matching failed');
        }
    } catch (error) {
        console.error('Match error:', error);
        alert('Failed to match with job: ' + error.message);
    } finally {
        hideLoading();
    }
}

function displayMatchResults(data) {
    // Display match score
    document.getElementById('matchPercentage').textContent = data.overall_score + '%';
    document.getElementById('matchLevel').textContent = data.match_level;
    
    // Display matched keywords
    const matchedKeywords = document.getElementById('matchedKeywords');
    matchedKeywords.innerHTML = '';
    
    if (data.matched_keywords && data.matched_keywords.length > 0) {
        data.matched_keywords.forEach(keyword => {
            const span = document.createElement('span');
            span.className = 'keyword-item';
            span.textContent = keyword;
            matchedKeywords.appendChild(span);
        });
    } else {
        matchedKeywords.innerHTML = '<p>No matched keywords found</p>';
    }
    
    // Display missing keywords
    const missingKeywords = document.getElementById('missingKeywords');
    missingKeywords.innerHTML = '';
    
    if (data.missing_keywords && data.missing_keywords.length > 0) {
        data.missing_keywords.forEach(keyword => {
            const span = document.createElement('span');
            span.className = 'keyword-item';
            span.textContent = keyword;
            missingKeywords.appendChild(span);
        });
    } else {
        missingKeywords.innerHTML = '<p>No missing keywords</p>';
    }
    
    // Display recommendations
    const recommendations = document.getElementById('matchRecommendations');
    recommendations.innerHTML = '';
    
    if (data.recommendations && data.recommendations.length > 0) {
        data.recommendations.forEach(rec => {
            const li = document.createElement('li');
            li.textContent = rec;
            recommendations.appendChild(li);
        });
    }
}

function showLoading(message) {
    loadingOverlay.querySelector('p').textContent = message;
    loadingOverlay.classList.remove('hidden');
}

function hideLoading() {
    loadingOverlay.classList.add('hidden');
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}
