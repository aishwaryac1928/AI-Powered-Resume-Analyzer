"""
ATS Scorer - Calculate ATS (Applicant Tracking System) score
Evaluate resume for ATS compatibility and provide recommendations
"""

from typing import Dict, List


class ATSScorer:
    """Calculate ATS compatibility score for resumes"""
    
    def __init__(self):
        """Initialize ATS scoring criteria"""
        self.weights = {
            'contact_info': 15,
            'formatting': 20,
            'keywords': 25,
            'sections': 15,
            'experience': 15,
            'skills': 10
        }
    
    def calculate_score(self, parsed_data: Dict, skills: Dict) -> Dict:
        """
        Calculate comprehensive ATS score
        
        Args:
            parsed_data: Parsed resume data
            skills: Extracted skills
            
        Returns:
            Dictionary with ATS score and breakdown
        """
        scores = {
            'contact_info': self._score_contact_info(parsed_data.get('contact', {})),
            'formatting': self._score_formatting(parsed_data),
            'keywords': self._score_keywords(skills),
            'sections': self._score_sections(parsed_data.get('sections', [])),
            'experience': self._score_experience(parsed_data.get('experience', [])),
            'skills': self._score_skills(skills)
        }
        
        # Calculate weighted total
        total_score = sum(
            scores[category] * self.weights[category] / 100
            for category in scores.keys()
        )
        
        result = {
            'total_score': round(total_score, 1),
            'category_scores': {k: round(v, 1) for k, v in scores.items()},
            'grade': self._get_grade(total_score),
            'pass_ats': total_score >= 70
        }
        
        return result
    
    def generate_recommendations(self, parsed_data: Dict, skills: Dict) -> List[str]:
        """Generate recommendations to improve ATS score"""
        recommendations = []
        
        # Contact information
        contact = parsed_data.get('contact', {})
        if not contact.get('email'):
            recommendations.append("❌ Add your email address")
        if not contact.get('phone'):
            recommendations.append("❌ Add your phone number")
        if not contact.get('linkedin'):
            recommendations.append("⚠️ Consider adding your LinkedIn profile")
        
        # Sections
        sections = parsed_data.get('sections', [])
        required_sections = ['education', 'experience', 'skills']
        for section in required_sections:
            if section not in sections:
                recommendations.append(f"❌ Add a '{section.title()}' section")
        
        # Skills
        skill_summary = skills.get('summary', {})
        if skill_summary.get('total_technical', 0) < 5:
            recommendations.append("⚠️ Add more technical skills (aim for 10-15)")
        
        # Experience
        experience = parsed_data.get('experience', [])
        if len(experience) < 2:
            recommendations.append("⚠️ Add more work experience entries with detailed descriptions")
        
        # Keywords density
        if skill_summary.get('total_overall', 0) < 10:
            recommendations.append("⚠️ Increase keyword density - add more relevant skills and technologies")
        
        # Education
        education = parsed_data.get('education', [])
        if not education:
            recommendations.append("❌ Add your education information")
        
        # Format recommendations
        recommendations.extend([
            "✅ Use standard section headings (Education, Experience, Skills)",
            "✅ Use bullet points for responsibilities and achievements",
            "✅ Include dates for education and experience",
            "✅ Quantify achievements with numbers and metrics",
            "✅ Use action verbs at the start of bullet points"
        ])
        
        return recommendations[:12]  # Return top 12 recommendations
    
    def _score_contact_info(self, contact: Dict) -> float:
        """Score contact information completeness"""
        score = 0.0
        max_score = 100.0
        
        # Email (required) - 40%
        if contact.get('email'):
            score += 40
        
        # Phone (required) - 40%
        if contact.get('phone'):
            score += 40
        
        # LinkedIn (optional but recommended) - 15%
        if contact.get('linkedin'):
            score += 15
        
        # Location (optional) - 5%
        if contact.get('location'):
            score += 5
        
        return min(score, max_score)
    
    def _score_formatting(self, parsed_data: Dict) -> float:
        """Score resume formatting and structure"""
        score = 0.0
        
        # Has clear sections - 40%
        sections = parsed_data.get('sections', [])
        if len(sections) >= 3:
            score += 40
        elif len(sections) >= 2:
            score += 25
        
        # Has organized experience - 30%
        experience = parsed_data.get('experience', [])
        if experience:
            # Check if experiences have dates
            exp_with_dates = sum(1 for exp in experience if exp.get('duration'))
            if len(experience) > 0:
                date_ratio = exp_with_dates / len(experience)
                score += 30 * date_ratio
        
        # Has education with details - 20%
        education = parsed_data.get('education', [])
        if education and any(edu.get('degree') or edu.get('institution') for edu in education):
            score += 20
        
        # Has professional summary - 10%
        if parsed_data.get('summary'):
            score += 10
        
        return min(score, 100.0)
    
    def _score_keywords(self, skills: Dict) -> float:
        """Score keyword density and relevance"""
        score = 0.0
        
        summary = skills.get('summary', {})
        total_technical = summary.get('total_technical', 0)
        total_soft = summary.get('total_soft', 0)
        
        # Technical skills - 60%
        if total_technical >= 15:
            score += 60
        elif total_technical >= 10:
            score += 50
        elif total_technical >= 5:
            score += 35
        else:
            score += total_technical * 5
        
        # Soft skills - 20%
        if total_soft >= 5:
            score += 20
        else:
            score += total_soft * 4
        
        # Domains/specializations - 20%
        domains = skills.get('domains', [])
        if len(domains) >= 3:
            score += 20
        elif len(domains) >= 1:
            score += 10
        
        return min(score, 100.0)
    
    def _score_sections(self, sections: List[str]) -> float:
        """Score presence of standard resume sections"""
        required_sections = ['education', 'experience', 'skills']
        optional_sections = ['projects', 'certifications', 'awards']
        
        score = 0.0
        
        # Required sections - 70%
        for section in required_sections:
            if section in sections:
                score += 70 / len(required_sections)
        
        # Optional sections - 30%
        for section in optional_sections:
            if section in sections:
                score += 30 / len(optional_sections)
        
        return min(score, 100.0)
    
    def _score_experience(self, experience: List[Dict]) -> float:
        """Score work experience content"""
        if not experience:
            return 0.0
        
        score = 0.0
        
        # Number of experiences - 40%
        if len(experience) >= 3:
            score += 40
        elif len(experience) >= 2:
            score += 30
        else:
            score += 20
        
        # Experiences with dates - 30%
        exp_with_dates = sum(1 for exp in experience if exp.get('duration'))
        if len(experience) > 0:
            date_ratio = exp_with_dates / len(experience)
            score += 30 * date_ratio
        
        # Experiences with company info - 30%
        exp_with_company = sum(1 for exp in experience if exp.get('company'))
        if len(experience) > 0:
            company_ratio = exp_with_company / len(experience)
            score += 30 * company_ratio
        
        return min(score, 100.0)
    
    def _score_skills(self, skills: Dict) -> float:
        """Score skills section quality"""
        score = 0.0
        
        # Variety of skill types - 50%
        skill_categories = ['programming_languages', 'frameworks', 'databases', 'tools']
        present_categories = sum(1 for cat in skill_categories if skills.get(cat))
        score += (present_categories / len(skill_categories)) * 50
        
        # Total number of skills - 30%
        summary = skills.get('summary', {})
        total = summary.get('total_overall', 0)
        if total >= 20:
            score += 30
        elif total >= 10:
            score += 20
        else:
            score += total * 1.5
        
        # Domain expertise - 20%
        domains = skills.get('domains', [])
        if len(domains) >= 3:
            score += 20
        elif len(domains) >= 1:
            score += 10
        
        return min(score, 100.0)
    
    def _get_grade(self, score: float) -> str:
        """Get letter grade for ATS score"""
        if score >= 90:
            return "A+"
        elif score >= 85:
            return "A"
        elif score >= 80:
            return "A-"
        elif score >= 75:
            return "B+"
        elif score >= 70:
            return "B"
        elif score >= 65:
            return "B-"
        elif score >= 60:
            return "C+"
        elif score >= 55:
            return "C"
        else:
            return "D"
