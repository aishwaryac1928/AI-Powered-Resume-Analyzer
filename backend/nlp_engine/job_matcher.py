"""
Job Matcher - Match resume with job description
Calculate similarity scores and identify gaps
"""

import re
from typing import Dict, List, Tuple
from collections import Counter
import math


class JobMatcher:
    """Match resumes with job descriptions using NLP techniques"""
    
    def __init__(self):
        """Initialize the job matcher"""
        self.stop_words = self._load_stop_words()
    
    def match(self, resume_text: str, job_description: str) -> Dict:
        """
        Match resume with job description
        
        Args:
            resume_text: Resume text
            job_description: Job description text
            
        Returns:
            Dictionary containing match results
        """
        # Tokenize and clean
        resume_tokens = self._tokenize(resume_text)
        job_tokens = self._tokenize(job_description)
        
        # Calculate various similarity scores
        cosine_sim = self._cosine_similarity(resume_tokens, job_tokens)
        jaccard_sim = self._jaccard_similarity(resume_tokens, job_tokens)
        keyword_match = self._keyword_match_score(resume_tokens, job_tokens)
        
        # Calculate overall match score (weighted average)
        overall_score = (
            cosine_sim * 0.4 +
            jaccard_sim * 0.3 +
            keyword_match * 0.3
        ) * 100
        
        # Identify missing keywords
        missing_keywords = self._find_missing_keywords(resume_tokens, job_tokens)
        
        # Identify matched keywords
        matched_keywords = self._find_matched_keywords(resume_tokens, job_tokens)
        
        # Extract required skills from job description
        required_skills = self._extract_job_requirements(job_description)
        
        # Generate recommendations
        recommendations = self._generate_match_recommendations(
            overall_score, missing_keywords, required_skills
        )
        
        result = {
            'overall_score': round(overall_score, 2),
            'similarity_scores': {
                'cosine': round(cosine_sim * 100, 2),
                'jaccard': round(jaccard_sim * 100, 2),
                'keyword_match': round(keyword_match * 100, 2)
            },
            'matched_keywords': matched_keywords[:20],  # Top 20
            'missing_keywords': missing_keywords[:15],  # Top 15
            'required_skills': required_skills,
            'recommendations': recommendations,
            'match_level': self._get_match_level(overall_score)
        }
        
        return result
    
    def _tokenize(self, text: str) -> List[str]:
        """Tokenize and clean text"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep alphanumeric and spaces
        text = re.sub(r'[^a-z0-9\s+#]', ' ', text)
        
        # Tokenize
        tokens = text.split()
        
        # Remove stop words and short tokens
        tokens = [t for t in tokens if t not in self.stop_words and len(t) > 2]
        
        return tokens
    
    def _cosine_similarity(self, tokens1: List[str], tokens2: List[str]) -> float:
        """Calculate cosine similarity between two token lists"""
        # Create frequency vectors
        freq1 = Counter(tokens1)
        freq2 = Counter(tokens2)
        
        # Get all unique terms
        all_terms = set(freq1.keys()) | set(freq2.keys())
        
        # Calculate dot product and magnitudes
        dot_product = sum(freq1.get(term, 0) * freq2.get(term, 0) for term in all_terms)
        
        magnitude1 = math.sqrt(sum(count ** 2 for count in freq1.values()))
        magnitude2 = math.sqrt(sum(count ** 2 for count in freq2.values()))
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        return dot_product / (magnitude1 * magnitude2)
    
    def _jaccard_similarity(self, tokens1: List[str], tokens2: List[str]) -> float:
        """Calculate Jaccard similarity"""
        set1 = set(tokens1)
        set2 = set(tokens2)
        
        intersection = len(set1 & set2)
        union = len(set1 | set2)
        
        if union == 0:
            return 0.0
        
        return intersection / union
    
    def _keyword_match_score(self, resume_tokens: List[str], job_tokens: List[str]) -> float:
        """Calculate keyword match score based on frequency"""
        resume_freq = Counter(resume_tokens)
        job_freq = Counter(job_tokens)
        
        # Weight by importance (frequency in job description)
        total_weight = sum(job_freq.values())
        matched_weight = sum(
            min(resume_freq.get(term, 0), count) 
            for term, count in job_freq.items()
        )
        
        if total_weight == 0:
            return 0.0
        
        return matched_weight / total_weight
    
    def _find_missing_keywords(self, resume_tokens: List[str], job_tokens: List[str]) -> List[str]:
        """Find important keywords missing from resume"""
        resume_set = set(resume_tokens)
        job_freq = Counter(job_tokens)
        
        # Find keywords in job description but not in resume
        missing = []
        for term, count in job_freq.most_common(30):
            if term not in resume_set and len(term) > 3:
                missing.append(term)
        
        return missing
    
    def _find_matched_keywords(self, resume_tokens: List[str], job_tokens: List[str]) -> List[str]:
        """Find keywords that match between resume and job description"""
        resume_set = set(resume_tokens)
        job_freq = Counter(job_tokens)
        
        matched = []
        for term, count in job_freq.most_common(50):
            if term in resume_set and len(term) > 3:
                matched.append(term)
        
        return matched
    
    def _extract_job_requirements(self, job_description: str) -> Dict[str, List[str]]:
        """Extract requirements from job description"""
        requirements = {
            'must_have': [],
            'nice_to_have': [],
            'experience_years': None
        }
        
        lines = job_description.lower().split('\n')
        
        # Look for requirement indicators
        must_have_indicators = ['required', 'must have', 'mandatory', 'essential']
        nice_to_have_indicators = ['preferred', 'nice to have', 'plus', 'bonus']
        
        for line in lines:
            # Extract experience years
            exp_match = re.search(r'(\d+)\+?\s*years?\s+(?:of\s+)?experience', line)
            if exp_match and not requirements['experience_years']:
                requirements['experience_years'] = exp_match.group(1)
            
            # Categorize requirements
            if any(indicator in line for indicator in must_have_indicators):
                requirements['must_have'].append(line.strip())
            elif any(indicator in line for indicator in nice_to_have_indicators):
                requirements['nice_to_have'].append(line.strip())
        
        return requirements
    
    def _generate_match_recommendations(
        self, 
        score: float, 
        missing_keywords: List[str],
        required_skills: Dict
    ) -> List[str]:
        """Generate recommendations based on match analysis"""
        recommendations = []
        
        if score < 50:
            recommendations.append("Your resume has low match with this job. Consider tailoring it more specifically.")
        elif score < 70:
            recommendations.append("Good match, but there's room for improvement. Focus on highlighting relevant experience.")
        else:
            recommendations.append("Excellent match! Your resume aligns well with the job requirements.")
        
        if missing_keywords:
            top_missing = missing_keywords[:5]
            recommendations.append(
                f"Consider adding these keywords to your resume: {', '.join(top_missing)}"
            )
        
        if required_skills['experience_years']:
            recommendations.append(
                f"This role requires {required_skills['experience_years']}+ years of experience. "
                "Make sure your experience is clearly highlighted."
            )
        
        if required_skills['must_have']:
            recommendations.append(
                f"Ensure you address all must-have requirements: {len(required_skills['must_have'])} found."
            )
        
        return recommendations
    
    def _get_match_level(self, score: float) -> str:
        """Get match level based on score"""
        if score >= 80:
            return "Excellent Match"
        elif score >= 70:
            return "Good Match"
        elif score >= 50:
            return "Moderate Match"
        else:
            return "Low Match"
    
    def _load_stop_words(self) -> set:
        """Load common stop words"""
        return {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with', 'the', 'this', 'but', 'they', 'have',
            'had', 'what', 'when', 'where', 'who', 'which', 'why', 'how'
        }
