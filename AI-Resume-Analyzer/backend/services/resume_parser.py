"""
Resume Parser Service
Extracts text and structured data from various resume formats
"""

import PyPDF2
import docx
import re
from typing import Dict, List, Any


class ResumeParser:
    """Parse resumes from different file formats"""
    
    def __init__(self):
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        self.phone_pattern = re.compile(r'(\+\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')
        self.url_pattern = re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+')
        
    def parse(self, filepath: str) -> Dict[str, Any]:
        """Parse resume and extract structured data"""
        
        # Extract text based on file type
        if filepath.endswith('.pdf'):
            text = self._extract_from_pdf(filepath)
        elif filepath.endswith('.docx'):
            text = self._extract_from_docx(filepath)
        elif filepath.endswith('.doc'):
            text = self._extract_from_doc(filepath)
        elif filepath.endswith('.txt'):
            text = self._extract_from_txt(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath}")
        
        # Extract structured information
        parsed_data = {
            'raw_text': text,
            'contact_info': self._extract_contact_info(text),
            'sections': self._identify_sections(text),
            'education': self._extract_education(text),
            'experience': self._extract_experience(text),
            'skills': self._extract_skills_section(text),
            'summary': self._extract_summary(text)
        }
        
        return parsed_data
    
    def _extract_from_pdf(self, filepath: str) -> str:
        """Extract text from PDF"""
        text = ""
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
        return text
    
    def _extract_from_docx(self, filepath: str) -> str:
        """Extract text from DOCX"""
        try:
            doc = docx.Document(filepath)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        except Exception as e:
            raise Exception(f"Error reading DOCX: {str(e)}")
        return text
    
    def _extract_from_doc(self, filepath: str) -> str:
        """Extract text from DOC (older format)"""
        # For older .doc files, would need additional library like antiword
        # For now, return error message
        raise NotImplementedError("DOC format support requires additional libraries")
    
    def _extract_from_txt(self, filepath: str) -> str:
        """Extract text from TXT"""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                text = file.read()
        except Exception as e:
            raise Exception(f"Error reading TXT: {str(e)}")
        return text
    
    def _extract_contact_info(self, text: str) -> Dict[str, Any]:
        """Extract contact information"""
        contact_info = {
            'email': None,
            'phone': None,
            'linkedin': None,
            'github': None,
            'portfolio': None
        }
        
        # Extract email
        email_match = self.email_pattern.search(text)
        if email_match:
            contact_info['email'] = email_match.group()
        
        # Extract phone
        phone_match = self.phone_pattern.search(text)
        if phone_match:
            contact_info['phone'] = phone_match.group()
        
        # Extract LinkedIn
        linkedin_match = re.search(r'linkedin\.com/in/[\w-]+', text, re.IGNORECASE)
        if linkedin_match:
            contact_info['linkedin'] = linkedin_match.group()
        
        # Extract GitHub
        github_match = re.search(r'github\.com/[\w-]+', text, re.IGNORECASE)
        if github_match:
            contact_info['github'] = github_match.group()
        
        return contact_info
    
    def _identify_sections(self, text: str) -> List[str]:
        """Identify resume sections"""
        section_keywords = [
            'summary', 'objective', 'profile', 'experience', 'work history',
            'education', 'skills', 'technical skills', 'projects', 'certifications',
            'achievements', 'awards', 'publications', 'languages'
        ]
        
        found_sections = []
        lines = text.split('\n')
        
        for line in lines:
            line_lower = line.lower().strip()
            for keyword in section_keywords:
                if keyword in line_lower and len(line.strip()) < 50:
                    found_sections.append(line.strip())
                    break
        
        return found_sections
    
    def _extract_education(self, text: str) -> List[Dict[str, str]]:
        """Extract education information"""
        education = []
        
        # Look for degree keywords
        degree_patterns = [
            r'(Bachelor|B\.S\.|B\.A\.|BS|BA|Master|M\.S\.|M\.A\.|MS|MA|PhD|Ph\.D\.)',
            r'(Diploma|Certificate|Associate)'
        ]
        
        lines = text.split('\n')
        for i, line in enumerate(lines):
            for pattern in degree_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    edu_entry = {
                        'degree': line.strip(),
                        'details': lines[i+1].strip() if i+1 < len(lines) else ''
                    }
                    education.append(edu_entry)
                    break
        
        return education
    
    def _extract_experience(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience"""
        # This is a simplified extraction
        # In production, would use more sophisticated NLP
        experience = []
        
        # Look for date patterns (years)
        date_pattern = r'(19|20)\d{2}\s*[-–]\s*((19|20)\d{2}|Present|Current)'
        
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if re.search(date_pattern, line):
                exp_entry = {
                    'title': lines[i-1].strip() if i > 0 else '',
                    'dates': line.strip(),
                    'description': ''
                }
                
                # Collect bullet points or description
                j = i + 1
                desc_lines = []
                while j < len(lines) and j < i + 5:
                    if lines[j].strip() and not re.search(date_pattern, lines[j]):
                        desc_lines.append(lines[j].strip())
                    j += 1
                
                exp_entry['description'] = ' '.join(desc_lines)
                experience.append(exp_entry)
        
        return experience
    
    def _extract_skills_section(self, text: str) -> List[str]:
        """Extract skills from skills section"""
        skills = []
        
        # Find skills section
        skills_section = ""
        lines = text.split('\n')
        in_skills_section = False
        
        for line in lines:
            if re.search(r'\b(skills|technical skills|core competencies)\b', line, re.IGNORECASE):
                in_skills_section = True
                continue
            
            if in_skills_section:
                if line.strip() and not re.search(r'\b(experience|education|projects)\b', line, re.IGNORECASE):
                    skills_section += line + " "
                else:
                    break
        
        # Parse skills (comma-separated or bullet points)
        if skills_section:
            # Split by common delimiters
            skill_items = re.split(r'[,•\-\n]', skills_section)
            skills = [s.strip() for s in skill_items if s.strip() and len(s.strip()) > 2]
        
        return skills
    
    def _extract_summary(self, text: str) -> str:
        """Extract professional summary/objective"""
        lines = text.split('\n')
        summary = ""
        
        for i, line in enumerate(lines):
            if re.search(r'\b(summary|objective|profile|about)\b', line, re.IGNORECASE):
                # Collect next few lines as summary
                j = i + 1
                summary_lines = []
                while j < len(lines) and j < i + 5:
                    if lines[j].strip() and not self._is_section_header(lines[j]):
                        summary_lines.append(lines[j].strip())
                    else:
                        break
                    j += 1
                
                summary = ' '.join(summary_lines)
                break
        
        return summary
    
    def _is_section_header(self, line: str) -> bool:
        """Check if line is likely a section header"""
        section_keywords = [
            'experience', 'education', 'skills', 'projects', 
            'certifications', 'awards', 'publications'
        ]
        
        line_lower = line.lower().strip()
        return any(keyword in line_lower for keyword in section_keywords) and len(line.strip()) < 50
