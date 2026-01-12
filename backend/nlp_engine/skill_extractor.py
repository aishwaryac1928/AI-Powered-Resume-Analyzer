"""
Skill Extractor - Extract and categorize skills from resume text
Uses NLP and keyword matching to identify technical and soft skills
"""

import re
from typing import Dict, List, Set
from collections import defaultdict


class SkillExtractor:
    """Extract skills from resume text"""
    
    def __init__(self):
        """Initialize with skill databases"""
        self.technical_skills = self._load_technical_skills()
        self.soft_skills = self._load_soft_skills()
        self.tools_and_frameworks = self._load_tools_frameworks()
    
    def extract_skills(self, text: str) -> Dict[str, List[str]]:
        """
        Extract all skills from resume text
        
        Args:
            text: Resume text
            
        Returns:
            Dictionary with categorized skills
        """
        text_lower = text.lower()
        
        extracted_skills = {
            'programming_languages': self._extract_category(text_lower, self.technical_skills['programming']),
            'frameworks': self._extract_category(text_lower, self.technical_skills['frameworks']),
            'databases': self._extract_category(text_lower, self.technical_skills['databases']),
            'cloud_platforms': self._extract_category(text_lower, self.technical_skills['cloud']),
            'tools': self._extract_category(text_lower, self.tools_and_frameworks),
            'soft_skills': self._extract_category(text_lower, self.soft_skills),
            'domains': self._extract_domains(text_lower)
        }
        
        # Add skill proficiency indicators
        extracted_skills['proficiency_levels'] = self._extract_proficiency(text)
        
        # Calculate skill counts
        extracted_skills['summary'] = {
            'total_technical': sum([
                len(extracted_skills['programming_languages']),
                len(extracted_skills['frameworks']),
                len(extracted_skills['databases']),
                len(extracted_skills['cloud_platforms']),
                len(extracted_skills['tools'])
            ]),
            'total_soft': len(extracted_skills['soft_skills']),
            'total_overall': sum([len(v) for k, v in extracted_skills.items() if isinstance(v, list)])
        }
        
        return extracted_skills
    
    def _extract_category(self, text: str, skill_list: List[str]) -> List[str]:
        """Extract skills from a specific category"""
        found_skills = []
        
        for skill in skill_list:
            # Use word boundaries for better matching
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, text):
                found_skills.append(skill)
        
        return sorted(list(set(found_skills)))
    
    def _extract_domains(self, text: str) -> List[str]:
        """Extract domain knowledge"""
        domains = {
            'Machine Learning': ['machine learning', 'ml', 'deep learning', 'neural network', 'ai'],
            'Natural Language Processing': ['nlp', 'natural language', 'text processing', 'language model'],
            'Computer Vision': ['computer vision', 'image processing', 'opencv', 'image recognition'],
            'Data Science': ['data science', 'data analysis', 'statistical analysis', 'analytics'],
            'Web Development': ['web development', 'frontend', 'backend', 'full stack', 'full-stack'],
            'Mobile Development': ['mobile development', 'android', 'ios', 'react native', 'flutter'],
            'DevOps': ['devops', 'ci/cd', 'continuous integration', 'deployment'],
            'Cloud Computing': ['cloud computing', 'cloud infrastructure', 'serverless'],
            'Cybersecurity': ['security', 'cybersecurity', 'penetration testing', 'encryption'],
            'Blockchain': ['blockchain', 'cryptocurrency', 'smart contracts', 'ethereum'],
            'IoT': ['iot', 'internet of things', 'embedded systems'],
            'Big Data': ['big data', 'hadoop', 'spark', 'data pipeline']
        }
        
        found_domains = []
        for domain, keywords in domains.items():
            if any(keyword in text for keyword in keywords):
                found_domains.append(domain)
        
        return found_domains
    
    def _extract_proficiency(self, text: str) -> Dict[str, List[str]]:
        """Extract proficiency levels for skills"""
        proficiency_keywords = {
            'expert': ['expert', 'advanced', 'mastery', 'proficient'],
            'intermediate': ['intermediate', 'working knowledge', 'familiar'],
            'beginner': ['beginner', 'basic', 'learning', 'exposure']
        }
        
        proficiency_levels = defaultdict(list)
        lines = text.lower().split('\n')
        
        for line in lines:
            for level, keywords in proficiency_keywords.items():
                if any(keyword in line for keyword in keywords):
                    # Extract skills mentioned in the same line
                    words = line.split()
                    proficiency_levels[level].extend([w for w in words if len(w) > 2])
        
        return dict(proficiency_levels)
    
    def _load_technical_skills(self) -> Dict[str, List[str]]:
        """Load technical skills database"""
        return {
            'programming': [
                'Python', 'JavaScript', 'Java', 'C++', 'C#', 'C', 'Go', 'Rust',
                'Ruby', 'PHP', 'Swift', 'Kotlin', 'TypeScript', 'R', 'Scala',
                'Perl', 'Objective-C', 'Dart', 'Julia', 'MATLAB', 'SQL',
                'HTML', 'CSS', 'Shell', 'Bash', 'PowerShell'
            ],
            'frameworks': [
                'React', 'Angular', 'Vue.js', 'Node.js', 'Django', 'Flask',
                'Spring', 'Express.js', 'FastAPI', 'Ruby on Rails', 'Laravel',
                'ASP.NET', '.NET', 'TensorFlow', 'PyTorch', 'Keras', 'Scikit-learn',
                'Pandas', 'NumPy', 'jQuery', 'Bootstrap', 'Tailwind CSS',
                'Next.js', 'Svelte', 'Electron', 'React Native', 'Flutter'
            ],
            'databases': [
                'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Oracle', 'SQL Server',
                'SQLite', 'Cassandra', 'DynamoDB', 'Firebase', 'Elasticsearch',
                'Neo4j', 'CouchDB', 'MariaDB', 'Snowflake', 'BigQuery'
            ],
            'cloud': [
                'AWS', 'Azure', 'Google Cloud', 'GCP', 'Heroku', 'DigitalOcean',
                'IBM Cloud', 'Oracle Cloud', 'Alibaba Cloud', 'Kubernetes',
                'Docker', 'OpenStack', 'CloudFlare', 'Vercel', 'Netlify'
            ]
        }
    
    def _load_soft_skills(self) -> List[str]:
        """Load soft skills database"""
        return [
            'Leadership', 'Communication', 'Teamwork', 'Problem-solving',
            'Critical thinking', 'Creativity', 'Adaptability', 'Time management',
            'Project management', 'Collaboration', 'Analytical thinking',
            'Decision making', 'Attention to detail', 'Organization',
            'Presentation', 'Negotiation', 'Conflict resolution',
            'Emotional intelligence', 'Mentoring', 'Strategic thinking',
            'Initiative', 'Flexibility', 'Multitasking', 'Customer service'
        ]
    
    def _load_tools_frameworks(self) -> List[str]:
        """Load tools and frameworks"""
        return [
            'Git', 'GitHub', 'GitLab', 'Bitbucket', 'Jira', 'Confluence',
            'Jenkins', 'Travis CI', 'CircleCI', 'Terraform', 'Ansible',
            'Puppet', 'Chef', 'Grafana', 'Prometheus', 'ELK Stack',
            'Tableau', 'Power BI', 'Looker', 'Apache Kafka', 'RabbitMQ',
            'Nginx', 'Apache', 'Postman', 'Swagger', 'VS Code', 'IntelliJ',
            'Eclipse', 'Vim', 'Emacs', 'Figma', 'Sketch', 'Adobe XD',
            'Photoshop', 'Illustrator', 'Slack', 'Trello', 'Asana'
        ]
    
    def get_all_skills(self) -> Dict[str, List[str]]:
        """Get all available skills in the database"""
        return {
            'technical': self.technical_skills,
            'soft': self.soft_skills,
            'tools': self.tools_and_frameworks
        }
    
    def calculate_skill_density(self, text: str) -> float:
        """Calculate skill density (skills per 100 words)"""
        words = len(text.split())
        if words == 0:
            return 0.0
        
        skills = self.extract_skills(text)
        total_skills = skills['summary']['total_overall']
        
        return (total_skills / words) * 100
