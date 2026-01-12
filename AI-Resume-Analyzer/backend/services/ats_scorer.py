"""
ATS (Applicant Tracking System) Scorer
Evaluates how well a resume will perform with ATS systems
"""

import re
from typing import Dict, Any, List


class ATSScorer:
    """Calculate ATS compatibility score"""
    
    def __init__(self):
        self.standard_sections = [
            'experience', 'education', 'skills', 'summary', 'work history',
            'professional experience', 'qualifications'
        ]
        
        self.problematic_elements = [
            'tables', 'text boxes', 'headers', 'footers', 'images', 'graphics'
        ]
    
    def calculate_score(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate overall ATS score and provide breakdown"""
        
        text = parsed_data.get('raw_text', '')
        
        scores = {
            'formatting': self._score_formatting(text),
            'keywords': self._score_keywords(parsed_data),
            'structure': self._score_structure(parsed_data),
            'contact_info': self._score_contact_info(parsed_data),
            'file_format': self._score_file_format()
        }
        
        # Calculate weighted overall score
        weights = {
            'formatting': 0.25,
            'keywords': 0.30,
            'structure': 0.25,
            'contact_info': 0.10,
            'file_format': 0.10
        }
        
        overall_score = sum(scores[key] * weights[key] for key in scores)
        
        return {
            'score': round(overall_score, 2),
            'breakdown': scores,
            'grade': self._get_grade(overall_score),
            'recommendations': self._generate_recommendations(scores, parsed_data)
        }
    
    def _score_formatting(self, text: str) -> float:
        """Score formatting simplicity (0-100)"""
        score = 100
        
        # Penalize special characters that might confuse ATS
        special_chars = ['|', '●', '◆', '►', '✓', '★']
        for char in special_chars:
            if char in text:
                score -= 5
        
        # Check for excessive whitespace
        lines = text.split('\n')
        empty_lines = sum(1 for line in lines if not line.strip())
        if empty_lines > len(lines) * 0.3:
            score -= 10
        
        # Penalize very long lines (might indicate tables)
        long_lines = sum(1 for line in lines if len(line) > 100)
        if long_lines > 5:
            score -= 15
        
        return max(0, score)
    
    def _score_keywords(self, parsed_data: Dict[str, Any]) -> float:
        """Score keyword presence and density (0-100)"""
        text = parsed_data.get('raw_text', '').lower()
        
        # Count important keywords
        keywords_found = 0
        
        # Check for skills
        skills = parsed_data.get('skills', [])
        if skills:
            keywords_found += min(len(skills), 10) * 2
        
        # Check for action verbs
        action_verbs = [
            'achieved', 'managed', 'led', 'developed', 'created', 'improved',
            'implemented', 'designed', 'analyzed', 'coordinated'
        ]
        for verb in action_verbs:
            if verb in text:
                keywords_found += 3
        
        # Check for industry terms
        industry_terms = ['project', 'team', 'client', 'business', 'strategy', 'analysis']
        for term in industry_terms:
            if term in text:
                keywords_found += 2
        
        # Calculate score (target: 40+ keyword points)
        score = min(keywords_found / 40 * 100, 100)
        
        return score
    
    def _score_structure(self, parsed_data: Dict[str, Any]) -> float:
        """Score resume structure and organization (0-100)"""
        score = 0
        
        # Check for standard sections (20 points each)
        sections = parsed_data.get('sections', [])
        sections_lower = [s.lower() for s in sections]
        
        required_sections = ['experience', 'education', 'skills']
        for req_section in required_sections:
            if any(req_section in section for section in sections_lower):
                score += 20
        
        # Bonus for having summary/objective (10 points)
        if parsed_data.get('summary'):
            score += 10
        
        # Bonus for clear contact information (20 points)
        contact = parsed_data.get('contact_info', {})
        if contact.get('email') and contact.get('phone'):
            score += 10
        
        # Bonus for chronological order indicators (10 points)
        text = parsed_data.get('raw_text', '')
        if re.search(r'\d{4}\s*[-–]\s*\d{4}', text):
            score += 10
        
        return min(score, 100)
    
    def _score_contact_info(self, parsed_data: Dict[str, Any]) -> float:
        """Score contact information completeness (0-100)"""
        contact = parsed_data.get('contact_info', {})
        
        score = 0
        
        if contact.get('email'):
            score += 30
        if contact.get('phone'):
            score += 30
        if contact.get('linkedin'):
            score += 20
        if contact.get('github') or contact.get('portfolio'):
            score += 20
        
        return min(score, 100)
    
    def _score_file_format(self) -> float:
        """Score file format (assuming DOCX or PDF is ideal)"""
        # In actual implementation, check the uploaded file format
        # For now, return optimal score assuming correct format
        return 100
    
    def _get_grade(self, score: float) -> str:
        """Convert score to letter grade"""
        if score >= 90:
            return 'A'
        elif score >= 80:
            return 'B'
        elif score >= 70:
            return 'C'
        elif score >= 60:
            return 'D'
        else:
            return 'F'
    
    def _generate_recommendations(self, scores: Dict[str, float], parsed_data: Dict[str, Any]) -> List[str]:
        """Generate specific recommendations for improvement"""
        recommendations = []
        
        # Formatting recommendations
        if scores['formatting'] < 80:
            recommendations.append("Use simple, clean formatting without tables, text boxes, or graphics")
            recommendations.append("Avoid special characters and stick to standard bullet points")
        
        # Keyword recommendations
        if scores['keywords'] < 70:
            recommendations.append("Add more relevant keywords and skills from job descriptions")
            recommendations.append("Include action verbs at the start of bullet points")
        
        # Structure recommendations
        if scores['structure'] < 70:
            recommendations.append("Use standard section headings: Experience, Education, Skills")
            recommendations.append("Organize experience in reverse chronological order")
        
        # Contact info recommendations
        if scores['contact_info'] < 80:
            contact = parsed_data.get('contact_info', {})
            if not contact.get('email'):
                recommendations.append("Add your email address at the top of the resume")
            if not contact.get('phone'):
                recommendations.append("Include your phone number in the contact section")
            if not contact.get('linkedin'):
                recommendations.append("Add your LinkedIn profile URL")
        
        # File format recommendation
        if scores['file_format'] < 100:
            recommendations.append("Save your resume as .docx or .pdf for best ATS compatibility")
        
        return recommendations
