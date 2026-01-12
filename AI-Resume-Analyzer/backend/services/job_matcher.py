"""
Job Matcher Service
Matches resume content against job descriptions using similarity algorithms
"""

import re
from typing import Dict, Any, List, Set
from collections import Counter
import math


class JobMatcher:
    """Match resumes with job descriptions"""
    
    def __init__(self):
        # Common stop words to ignore
        self.stop_words = {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with', 'or', 'but', 'this', 'have', 'can'
        }
        
        # Important categories for matching
        self.skill_categories = [
            'technical', 'management', 'communication', 'analytical', 'creative'
        ]
    
    def match(self, parsed_data: Dict[str, Any], job_description: str) -> Dict[str, Any]:
        """Match resume against job description"""
        
        resume_text = parsed_data.get('raw_text', '')
        
        # Calculate various match scores
        match_results = {
            'overall_score': 0,
            'skill_match': self._match_skills(parsed_data, job_description),
            'keyword_match': self._match_keywords(resume_text, job_description),
            'experience_match': self._match_experience(parsed_data, job_description),
            'cosine_similarity': self._calculate_cosine_similarity(resume_text, job_description),
            'missing_keywords': self._find_missing_keywords(resume_text, job_description),
            'matched_skills': self._get_matched_skills(parsed_data, job_description)
        }
        
        # Calculate weighted overall score
        match_results['overall_score'] = self._calculate_overall_score(match_results)
        match_results['match_level'] = self._get_match_level(match_results['overall_score'])
        
        return match_results
    
    def calculate_match_score(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """Simple match score calculation"""
        similarity = self._calculate_cosine_similarity(resume_text, job_description)
        
        return {
            'score': round(similarity * 100, 2),
            'level': self._get_match_level(similarity * 100)
        }
    
    def _match_skills(self, parsed_data: Dict[str, Any], job_description: str) -> Dict[str, Any]:
        """Match skills from resume with job requirements"""
        job_desc_lower = job_description.lower()
        
        # Extract all skills from resume
        resume_skills = set()
        skills_data = parsed_data.get('skills', [])
        
        if isinstance(skills_data, list):
            resume_skills = set(skill.lower() for skill in skills_data)
        elif isinstance(skills_data, dict):
            for category, skills_list in skills_data.items():
                resume_skills.update(skill.lower() for skill in skills_list)
        
        # Find which resume skills are mentioned in job description
        matched_skills = []
        for skill in resume_skills:
            if skill in job_desc_lower:
                matched_skills.append(skill)
        
        # Calculate match percentage
        if resume_skills:
            match_percentage = (len(matched_skills) / len(resume_skills)) * 100
        else:
            match_percentage = 0
        
        return {
            'score': round(match_percentage, 2),
            'matched_count': len(matched_skills),
            'total_skills': len(resume_skills),
            'matched_skills': matched_skills
        }
    
    def _match_keywords(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """Match important keywords between resume and job description"""
        # Extract keywords from job description
        job_keywords = self._extract_keywords(job_description)
        resume_keywords = self._extract_keywords(resume_text)
        
        # Find intersection
        matched_keywords = job_keywords & resume_keywords
        
        # Calculate match score
        if job_keywords:
            match_score = (len(matched_keywords) / len(job_keywords)) * 100
        else:
            match_score = 0
        
        return {
            'score': round(match_score, 2),
            'matched_count': len(matched_keywords),
            'required_count': len(job_keywords),
            'keywords': list(matched_keywords)
        }
    
    def _match_experience(self, parsed_data: Dict[str, Any], job_description: str) -> Dict[str, Any]:
        """Match experience level and type"""
        job_desc_lower = job_description.lower()
        
        # Extract years of experience from job description
        required_years = self._extract_years_required(job_desc_lower)
        
        # Extract years from resume
        experience_entries = parsed_data.get('experience', [])
        resume_years = len(experience_entries)  # Simplified: count number of positions
        
        # Check for experience level keywords
        levels = {
            'entry': ['entry level', 'junior', 'graduate', 'associate'],
            'mid': ['mid level', 'intermediate', 'experienced'],
            'senior': ['senior', 'lead', 'principal', 'staff']
        }
        
        job_level = None
        for level, keywords in levels.items():
            if any(keyword in job_desc_lower for keyword in keywords):
                job_level = level
                break
        
        return {
            'required_years': required_years,
            'resume_positions': resume_years,
            'level': job_level,
            'match': resume_years >= required_years if required_years else True
        }
    
    def _calculate_cosine_similarity(self, text1: str, text2: str) -> float:
        """Calculate cosine similarity between two texts"""
        # Tokenize and create word frequency vectors
        words1 = self._tokenize(text1.lower())
        words2 = self._tokenize(text2.lower())
        
        # Create vocabulary
        vocab = set(words1) | set(words2)
        
        # Create frequency vectors
        vec1 = [words1.count(word) for word in vocab]
        vec2 = [words2.count(word) for word in vocab]
        
        # Calculate cosine similarity
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        magnitude1 = math.sqrt(sum(a * a for a in vec1))
        magnitude2 = math.sqrt(sum(b * b for b in vec2))
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        return dot_product / (magnitude1 * magnitude2)
    
    def _find_missing_keywords(self, resume_text: str, job_description: str) -> List[str]:
        """Find important keywords from job description missing in resume"""
        job_keywords = self._extract_keywords(job_description)
        resume_keywords = self._extract_keywords(resume_text)
        
        missing = job_keywords - resume_keywords
        
        # Prioritize by frequency in job description
        job_word_freq = Counter(self._tokenize(job_description.lower()))
        
        # Sort missing keywords by frequency in job description
        missing_sorted = sorted(missing, key=lambda x: job_word_freq[x], reverse=True)
        
        return missing_sorted[:20]  # Return top 20 missing keywords
    
    def _get_matched_skills(self, parsed_data: Dict[str, Any], job_description: str) -> List[str]:
        """Get list of skills from resume that match job description"""
        job_desc_lower = job_description.lower()
        
        matched = []
        skills_data = parsed_data.get('skills', [])
        
        if isinstance(skills_data, list):
            skills_list = skills_data
        elif isinstance(skills_data, dict):
            skills_list = []
            for category, skills in skills_data.items():
                skills_list.extend(skills)
        else:
            skills_list = []
        
        for skill in skills_list:
            if skill.lower() in job_desc_lower:
                matched.append(skill)
        
        return matched
    
    def _extract_keywords(self, text: str) -> Set[str]:
        """Extract meaningful keywords from text"""
        words = self._tokenize(text.lower())
        
        # Filter out stop words and short words
        keywords = {
            word for word in words 
            if word not in self.stop_words and len(word) > 3
        }
        
        return keywords
    
    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        # Remove special characters and split
        text = re.sub(r'[^\w\s]', ' ', text)
        return text.split()
    
    def _extract_years_required(self, job_description: str) -> int:
        """Extract required years of experience from job description"""
        # Look for patterns like "3+ years", "5-7 years", "3 to 5 years"
        patterns = [
            r'(\d+)\+?\s*(?:to|\-)\s*\d+\s*years?',
            r'(\d+)\+\s*years?',
            r'minimum\s+of\s+(\d+)\s+years?'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, job_description, re.IGNORECASE)
            if match:
                return int(match.group(1))
        
        return 0
    
    def _calculate_overall_score(self, match_results: Dict[str, Any]) -> float:
        """Calculate weighted overall match score"""
        weights = {
            'skill_match': 0.35,
            'keyword_match': 0.30,
            'cosine_similarity': 0.25,
            'experience_match': 0.10
        }
        
        score = 0
        
        # Skill match score
        score += match_results['skill_match']['score'] * weights['skill_match']
        
        # Keyword match score
        score += match_results['keyword_match']['score'] * weights['keyword_match']
        
        # Cosine similarity (convert to percentage)
        score += match_results['cosine_similarity'] * 100 * weights['cosine_similarity']
        
        # Experience match (simplified: 100 if match, 50 if not)
        exp_score = 100 if match_results['experience_match']['match'] else 50
        score += exp_score * weights['experience_match']
        
        return round(score, 2)
    
    def _get_match_level(self, score: float) -> str:
        """Convert score to match level"""
        if score >= 80:
            return 'Excellent Match'
        elif score >= 70:
            return 'Good Match'
        elif score >= 60:
            return 'Fair Match'
        elif score >= 50:
            return 'Moderate Match'
        else:
            return 'Low Match'
