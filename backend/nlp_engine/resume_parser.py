"""
Resume Parser - Extract structured information from resume text
Uses NLP techniques to identify and extract key information
"""

import re
import spacy
from datetime import datetime
from typing import Dict, List, Optional


class ResumeParser:
    """Parse resume text and extract structured information"""
    
    def __init__(self):
        """Initialize the parser with spaCy model"""
        try:
            self.nlp = spacy.load('en_core_web_sm')
        except OSError:
            print("Warning: spaCy model not found. Install with: python -m spacy download en_core_web_sm")
            self.nlp = None
    
    def parse(self, text: str) -> Dict:
        """
        Parse resume text and extract information
        
        Args:
            text: Raw resume text
            
        Returns:
            Dictionary containing parsed information
        """
        parsed_data = {
            'contact': self._extract_contact_info(text),
            'education': self._extract_education(text),
            'experience': self._extract_experience(text),
            'summary': self._extract_summary(text),
            'sections': self._identify_sections(text),
            'total_experience_years': self._calculate_experience_years(text)
        }
        
        return parsed_data
    
    def _extract_contact_info(self, text: str) -> Dict:
        """Extract contact information (email, phone, LinkedIn, etc.)"""
        contact = {
            'email': None,
            'phone': None,
            'linkedin': None,
            'github': None,
            'location': None
        }
        
        # Extract email
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        email_match = re.search(email_pattern, text)
        if email_match:
            contact['email'] = email_match.group()
        
        # Extract phone
        phone_patterns = [
            r'\+?1?\s*\(?(\d{3})\)?[\s.-]?(\d{3})[\s.-]?(\d{4})',
            r'\+?\d{1,3}[\s.-]?\(?\d{1,4}\)?[\s.-]?\d{1,4}[\s.-]?\d{1,9}'
        ]
        for pattern in phone_patterns:
            phone_match = re.search(pattern, text)
            if phone_match:
                contact['phone'] = phone_match.group()
                break
        
        # Extract LinkedIn
        linkedin_pattern = r'(?:linkedin\.com/in/|linkedin\.com/profile/)[\w-]+'
        linkedin_match = re.search(linkedin_pattern, text, re.IGNORECASE)
        if linkedin_match:
            contact['linkedin'] = linkedin_match.group()
        
        # Extract GitHub
        github_pattern = r'(?:github\.com/)[\w-]+'
        github_match = re.search(github_pattern, text, re.IGNORECASE)
        if github_match:
            contact['github'] = github_match.group()
        
        # Extract location using NLP (if available)
        if self.nlp:
            doc = self.nlp(text[:500])  # Check first 500 chars for location
            locations = [ent.text for ent in doc.ents if ent.label_ in ['GPE', 'LOC']]
            if locations:
                contact['location'] = locations[0]
        
        return contact
    
    def _extract_education(self, text: str) -> List[Dict]:
        """Extract education information"""
        education = []
        
        # Common degree patterns
        degree_patterns = [
            r'\b(?:Bachelor|B\.?S\.?|B\.?A\.?|Master|M\.?S\.?|M\.?A\.?|PhD|Ph\.?D\.?|MBA|M\.?B\.?A\.?)\b.*?(?:in|of)?\s+[\w\s]+',
            r'\b(?:Bachelor|Master|PhD|Doctorate)\s+(?:of\s+)?(?:Science|Arts|Engineering|Business|Technology).*?(?:in|of)?\s+[\w\s]+'
        ]
        
        for pattern in degree_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                education.append({
                    'degree': match.group().strip(),
                    'year': self._extract_year_near_text(text, match.start())
                })
        
        # Extract university names using NLP
        if self.nlp:
            doc = self.nlp(text)
            universities = [ent.text for ent in doc.ents if ent.label_ == 'ORG' and 
                          any(word in ent.text.lower() for word in ['university', 'college', 'institute', 'school'])]
            
            for uni in universities[:3]:  # Limit to first 3 universities found
                if not any(edu.get('institution') == uni for edu in education):
                    education.append({
                        'institution': uni,
                        'year': None
                    })
        
        return education
    
    def _extract_experience(self, text: str) -> List[Dict]:
        """Extract work experience"""
        experience = []
        
        # Look for job titles and companies
        job_title_indicators = [
            'software engineer', 'developer', 'analyst', 'manager', 'consultant',
            'engineer', 'architect', 'scientist', 'designer', 'specialist',
            'coordinator', 'administrator', 'director', 'lead', 'senior'
        ]
        
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            # Check if line contains job title indicator
            if any(title in line_lower for title in job_title_indicators):
                # Look for company name in nearby lines
                company = None
                duration = None
                
                # Check surrounding lines for company and duration
                context_range = range(max(0, i-2), min(len(lines), i+3))
                context = ' '.join([lines[j] for j in context_range])
                
                # Extract dates/duration
                date_pattern = r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}\b|\b\d{4}\b'
                dates = re.findall(date_pattern, context, re.IGNORECASE)
                if len(dates) >= 2:
                    duration = f"{dates[0]} - {dates[1]}"
                elif len(dates) == 1:
                    duration = f"{dates[0]} - Present"
                
                experience.append({
                    'title': line.strip(),
                    'company': company,
                    'duration': duration
                })
        
        return experience[:5]  # Limit to first 5 experiences
    
    def _extract_summary(self, text: str) -> Optional[str]:
        """Extract professional summary or objective"""
        summary_keywords = ['summary', 'objective', 'profile', 'about', 'overview']
        
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            
            if any(keyword in line_lower for keyword in summary_keywords):
                # Extract next few lines as summary
                summary_lines = []
                for j in range(i+1, min(i+6, len(lines))):
                    if lines[j].strip() and not lines[j].isupper():
                        summary_lines.append(lines[j].strip())
                    else:
                        break
                
                if summary_lines:
                    return ' '.join(summary_lines)
        
        return None
    
    def _identify_sections(self, text: str) -> List[str]:
        """Identify major sections in the resume"""
        sections = []
        
        section_keywords = {
            'education': ['education', 'academic', 'qualification'],
            'experience': ['experience', 'employment', 'work history'],
            'skills': ['skills', 'technical skills', 'competencies'],
            'projects': ['projects', 'portfolio'],
            'certifications': ['certifications', 'certificates', 'licenses'],
            'awards': ['awards', 'achievements', 'honors']
        }
        
        text_lower = text.lower()
        
        for section_name, keywords in section_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                sections.append(section_name)
        
        return sections
    
    def _calculate_experience_years(self, text: str) -> Optional[float]:
        """Calculate total years of experience from dates mentioned"""
        year_pattern = r'\b(19|20)\d{2}\b'
        years = [int(year) for year in re.findall(year_pattern, text)]
        
        if len(years) >= 2:
            years.sort()
            # Calculate difference between earliest and latest year
            total_years = years[-1] - years[0]
            return min(total_years, 40)  # Cap at 40 years
        
        return None
    
    def _extract_year_near_text(self, text: str, position: int, window: int = 100) -> Optional[str]:
        """Extract year near a given position in text"""
        start = max(0, position - window)
        end = min(len(text), position + window)
        context = text[start:end]
        
        year_pattern = r'\b(19|20)\d{2}\b'
        years = re.findall(year_pattern, context)
        
        return years[0] if years else None
