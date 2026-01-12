"""
NLP Analyzer Service
Advanced natural language processing for resume analysis
Uses spaCy for entity recognition and text analysis
"""

import spacy
import re
from typing import Dict, List, Any
from collections import Counter


class NLPAnalyzer:
    """Perform NLP analysis on resume text"""
    
    def __init__(self):
        try:
            # Load spaCy model (you'll need to download this: python -m spacy download en_core_web_sm)
            self.nlp = spacy.load('en_core_web_sm')
        except:
            # Fallback to basic analysis if spaCy not available
            self.nlp = None
        
        # Common tech skills database
        self.tech_skills = {
            'languages': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 
                         'kotlin', 'go', 'rust', 'typescript', 'r', 'matlab', 'scala'],
            'frameworks': ['react', 'angular', 'vue', 'django', 'flask', 'spring', 'node.js', 
                          'express', '.net', 'laravel', 'rails', 'fastapi'],
            'databases': ['sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'cassandra', 
                         'oracle', 'dynamodb', 'elasticsearch'],
            'cloud': ['aws', 'azure', 'gcp', 'google cloud', 'heroku', 'docker', 'kubernetes'],
            'tools': ['git', 'jenkins', 'jira', 'tableau', 'power bi', 'jupyter', 'vs code'],
            'ml_ai': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn',
                     'keras', 'nlp', 'computer vision', 'neural networks']
        }
        
        self.action_verbs = [
            'achieved', 'improved', 'developed', 'created', 'designed', 'implemented',
            'managed', 'led', 'launched', 'built', 'established', 'increased', 'reduced',
            'optimized', 'streamlined', 'collaborated', 'spearheaded', 'delivered'
        ]
    
    def analyze(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """Perform comprehensive NLP analysis"""
        
        text = parsed_data.get('raw_text', '')
        
        analysis = {
            'skills': self.extract_skills(text),
            'action_verbs': self.extract_action_verbs(text),
            'entities': self.extract_entities(text),
            'sentiment': self.analyze_sentiment(text),
            'readability': self.calculate_readability(text),
            'has_metrics': self.check_for_metrics(text),
            'keyword_density': self.calculate_keyword_density(text),
            'section_completeness': self.check_section_completeness(parsed_data)
        }
        
        return analysis
    
    def extract_skills(self, text: str) -> Dict[str, List[str]]:
        """Extract categorized skills from text"""
        text_lower = text.lower()
        
        found_skills = {
            'languages': [],
            'frameworks': [],
            'databases': [],
            'cloud': [],
            'tools': [],
            'ml_ai': [],
            'other': []
        }
        
        # Search for each skill category
        for category, skills_list in self.tech_skills.items():
            for skill in skills_list:
                if skill in text_lower:
                    found_skills[category].append(skill)
        
        # Use spaCy for additional skill extraction if available
        if self.nlp:
            doc = self.nlp(text)
            for chunk in doc.noun_chunks:
                chunk_text = chunk.text.lower()
                # Look for potential skills (noun phrases)
                if 2 < len(chunk_text.split()) < 4:
                    if not any(chunk_text in skills for skills in found_skills.values()):
                        # Check if it might be a skill based on context
                        if any(tech_word in chunk_text for tech_word in ['development', 'programming', 'analysis', 'management']):
                            found_skills['other'].append(chunk_text)
        
        # Remove duplicates
        for category in found_skills:
            found_skills[category] = list(set(found_skills[category]))
        
        return found_skills
    
    def extract_action_verbs(self, text: str) -> Dict[str, Any]:
        """Extract and analyze action verbs"""
        text_lower = text.lower()
        
        found_verbs = []
        verb_count = 0
        
        for verb in self.action_verbs:
            count = text_lower.count(verb)
            if count > 0:
                found_verbs.append(verb)
                verb_count += count
        
        return {
            'verbs': found_verbs,
            'count': verb_count,
            'diversity': len(found_verbs)
        }
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Extract named entities using spaCy"""
        entities = {
            'organizations': [],
            'locations': [],
            'dates': [],
            'persons': []
        }
        
        if not self.nlp:
            return entities
        
        doc = self.nlp(text)
        
        for ent in doc.ents:
            if ent.label_ == 'ORG':
                entities['organizations'].append(ent.text)
            elif ent.label_ == 'GPE' or ent.label_ == 'LOC':
                entities['locations'].append(ent.text)
            elif ent.label_ == 'DATE':
                entities['dates'].append(ent.text)
            elif ent.label_ == 'PERSON':
                entities['persons'].append(ent.text)
        
        # Remove duplicates
        for key in entities:
            entities[key] = list(set(entities[key]))
        
        return entities
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """Analyze overall tone and sentiment"""
        # Simple sentiment analysis based on keywords
        positive_words = ['achieved', 'successful', 'improved', 'excellent', 'outstanding',
                         'increased', 'awarded', 'recognized', 'led', 'innovative']
        negative_words = ['failed', 'struggled', 'difficult', 'challenging', 'problem']
        
        text_lower = text.lower()
        
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        total = positive_count + negative_count
        if total == 0:
            sentiment_score = 0.5
        else:
            sentiment_score = positive_count / total
        
        return {
            'score': sentiment_score,
            'tone': 'positive' if sentiment_score > 0.6 else 'neutral' if sentiment_score > 0.4 else 'negative',
            'positive_indicators': positive_count,
            'negative_indicators': negative_count
        }
    
    def calculate_readability(self, text: str) -> Dict[str, Any]:
        """Calculate readability metrics"""
        sentences = re.split(r'[.!?]+', text)
        words = text.split()
        
        num_sentences = len([s for s in sentences if s.strip()])
        num_words = len(words)
        
        if num_sentences == 0:
            return {'score': 0, 'level': 'N/A'}
        
        avg_sentence_length = num_words / num_sentences
        
        # Simple readability score (0-100)
        # Ideal resume: 15-20 words per sentence
        if 15 <= avg_sentence_length <= 20:
            score = 100
        elif avg_sentence_length < 15:
            score = max(0, 100 - (15 - avg_sentence_length) * 5)
        else:
            score = max(0, 100 - (avg_sentence_length - 20) * 5)
        
        return {
            'score': round(score, 2),
            'avg_sentence_length': round(avg_sentence_length, 2),
            'total_words': num_words,
            'total_sentences': num_sentences
        }
    
    def check_for_metrics(self, text: str) -> bool:
        """Check if resume contains quantifiable achievements"""
        # Look for numbers, percentages, dollar amounts
        metric_patterns = [
            r'\d+%',  # Percentages
            r'\$\d+',  # Dollar amounts
            r'\d+\+',  # Numbers with +
            r'\d{1,3}(,\d{3})*',  # Large numbers with commas
        ]
        
        for pattern in metric_patterns:
            if re.search(pattern, text):
                return True
        
        return False
    
    def calculate_keyword_density(self, text: str) -> Dict[str, int]:
        """Calculate density of important keywords"""
        # Common resume keywords
        keywords = [
            'leadership', 'management', 'development', 'design', 'analysis',
            'strategy', 'team', 'project', 'business', 'technical'
        ]
        
        text_lower = text.lower()
        density = {}
        
        for keyword in keywords:
            count = text_lower.count(keyword)
            if count > 0:
                density[keyword] = count
        
        # Sort by frequency
        density = dict(sorted(density.items(), key=lambda x: x[1], reverse=True))
        
        return density
    
    def check_section_completeness(self, parsed_data: Dict[str, Any]) -> Dict[str, bool]:
        """Check which important sections are present"""
        completeness = {
            'has_contact_info': bool(parsed_data.get('contact_info', {}).get('email')),
            'has_summary': bool(parsed_data.get('summary')),
            'has_experience': bool(parsed_data.get('experience')),
            'has_education': bool(parsed_data.get('education')),
            'has_skills': bool(parsed_data.get('skills'))
        }
        
        completeness['overall_score'] = sum(completeness.values()) / len(completeness) * 100
        
        return completeness
