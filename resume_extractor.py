#!/usr/bin/env python3
"""
Resume PDF Extractor
Extracts comprehensive information from resume PDFs including contact details,
skills, education, experience, and more. Supports both text-based and 
image-based PDFs using OCR technology.

Author: Nisarga Lokhande
GitHub: https://github.com/nikobuddy
LinkedIn: https://www.linkedin.com/in/nslokhande/
"""

import os
import re
import csv
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import logging

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

try:
    from pdf2image import convert_from_path
    import pytesseract
except ImportError:
    convert_from_path = None
    pytesseract = None

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ResumeExtractor:
    """Extract contact information from resume PDFs"""
    
    def __init__(self, pdf_folder: str = "pdf", output_csv: str = "extracted_data.csv", 
                 processed_folder: str = "scan pdf", overwrite_csv: bool = False):
        self.pdf_folder = Path(pdf_folder)
        self.output_csv = Path(output_csv)
        self.processed_folder = Path(processed_folder)
        self.overwrite_csv = overwrite_csv
        
        # Create folders if they don't exist
        self.pdf_folder.mkdir(exist_ok=True)
        self.processed_folder.mkdir(exist_ok=True)
        
        # Email regex pattern (comprehensive)
        self.email_pattern = re.compile(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            re.IGNORECASE
        )
        
        # Phone number patterns (various formats)
        self.phone_patterns = [
            re.compile(r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}'),  # General
            re.compile(r'\+?\d{10,15}'),  # Simple digits
            re.compile(r'\(\d{3}\)\s?\d{3}[-.\s]?\d{4}'),  # (123) 456-7890
            re.compile(r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}'),  # 123-456-7890
            re.compile(r'\+?\d{1,3}[-.\s]?\d{10}'),  # International
        ]
        
        # Common skills keywords
        self.skill_keywords = [
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust', 'swift', 'kotlin',
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 'flask', 'spring',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'oracle', 'sqlite',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab',
            'machine learning', 'deep learning', 'ai', 'tensorflow', 'pytorch', 'scikit-learn',
            'data analysis', 'data science', 'pandas', 'numpy', 'matplotlib', 'seaborn',
            'agile', 'scrum', 'devops', 'ci/cd', 'linux', 'unix', 'windows',
            'rest api', 'graphql', 'microservices', 'api development',
            'project management', 'leadership', 'communication', 'teamwork', 'problem solving'
        ]
        
    def extract_text_from_pdf(self, pdf_path: Path) -> str:
        """Extract text from PDF using multiple methods"""
        text = ""
        
        # Method 1: Try pdfplumber (for text-based PDFs)
        if pdfplumber:
            try:
                with pdfplumber.open(pdf_path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                if text.strip():
                    logger.info(f"Extracted text using pdfplumber from {pdf_path.name}")
                    return text
            except Exception as e:
                logger.debug(f"pdfplumber failed for {pdf_path.name}: {e}")
        
        # Method 2: Try PyMuPDF (fitz) - very robust
        if fitz:
            try:
                doc = fitz.open(pdf_path)
                for page_num in range(len(doc)):
                    page = doc[page_num]
                    page_text = page.get_text()
                    if page_text:
                        text += page_text + "\n"
                doc.close()
                if text.strip():
                    logger.info(f"Extracted text using PyMuPDF from {pdf_path.name}")
                    return text
            except Exception as e:
                logger.debug(f"PyMuPDF failed for {pdf_path.name}: {e}")
        
        # Method 3: Try PyPDF2 (fallback)
        if PyPDF2:
            try:
                with open(pdf_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    for page in pdf_reader.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                if text.strip():
                    logger.info(f"Extracted text using PyPDF2 from {pdf_path.name}")
                    return text
            except Exception as e:
                logger.debug(f"PyPDF2 failed for {pdf_path.name}: {e}")
        
        # Method 4: Try OCR (for image-based PDFs)
        if convert_from_path and pytesseract:
            try:
                logger.info(f"Attempting OCR for {pdf_path.name}")
                # Check if poppler is available
                images = convert_from_path(str(pdf_path), dpi=300, first_page=1, last_page=5)
                for image in images:
                    ocr_text = pytesseract.image_to_string(image, lang='eng')
                    text += ocr_text + "\n"
                if text.strip():
                    logger.info(f"Extracted text using OCR from {pdf_path.name}")
                    return text
            except Exception as e:
                logger.debug(f"OCR failed for {pdf_path.name}: {e}")
        
        # If all methods fail, return empty string
        logger.error(f"Could not extract text from {pdf_path.name} using any method")
        return text
    
    def extract_email(self, text: str) -> Optional[str]:
        """Extract email address from text - improved to capture all valid emails properly"""
        emails = self.email_pattern.findall(text)
        if emails:
            # Filter out common false positives
            invalid_patterns = [
                r'example\.com',
                r'test@',
                r'sample@',
                r'your@',
                r'email@',
                r'@example',
                r'\.png',
                r'\.jpg',
                r'\.gif',
                r'\.pdf'
            ]
            
            valid_emails = []
            for email in emails:
                email_lower = email.lower().strip()
                # Skip if matches invalid patterns
                if any(re.search(pattern, email_lower) for pattern in invalid_patterns):
                    continue
                # Skip if too short or doesn't look like a real email
                if len(email_lower) < 5 or email_lower.count('@') != 1:
                    continue
                # Ensure it has a valid domain extension
                if '.' in email_lower.split('@')[1]:
                    valid_emails.append(email)
            
            if valid_emails:
                # Return the first valid email, prefer common domains
                preferred_domains = ['.com', '.org', '.edu', '.net', '.in', '.co', '.io', '.me']
                for email in valid_emails:
                    email_lower = email.lower()
                    if any(domain in email_lower for domain in preferred_domains):
                        return email.strip()
                # Return first valid email if no preferred domain found
                return valid_emails[0].strip()
        return None
    
    def extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number from text"""
        # Clean text for better phone extraction
        cleaned_text = re.sub(r'[^\d\s\+\-\(\)\.]', ' ', text)
        
        for pattern in self.phone_patterns:
            matches = pattern.findall(cleaned_text)
            if matches:
                # Filter out invalid phone numbers (too short or too long)
                for match in matches:
                    digits_only = re.sub(r'\D', '', match)
                    if 10 <= len(digits_only) <= 15:
                        # Clean up the phone number
                        phone = re.sub(r'\s+', ' ', match.strip())
                        return phone
        
        return None
    
    def extract_name(self, text: str) -> Optional[str]:
        """Extract name from resume text - improved to better identify person names"""
        lines = text.split('\n')
        
        # Strategy 1: Look for common name patterns in first few lines (most resumes have name at top)
        name_patterns = [
            re.compile(r'^[A-Z][a-z]+\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?$'),  # First Last or First Middle Last
            re.compile(r'^[A-Z][A-Z\s]+$'),  # All caps names
            re.compile(r'^[A-Z][a-z]+\s+[A-Z]\.?\s+[A-Z][a-z]+$'),  # First M. Last
        ]
        
        # Extended skip keywords
        skip_keywords = [
            'resume', 'cv', 'curriculum', 'vitae', 'email', 'phone', 'mobile', 'tel',
            'address', 'objective', 'summary', 'experience', 'education', 'skills',
            'profile', 'about', 'contact', 'linkedin', 'github', 'portfolio', 'website',
            'professional', 'career', 'qualification', 'certification', 'project'
        ]
        
        # Check first 15 lines for name (increased from 10)
        for line in lines[:15]:
            line = line.strip()
            if not line or len(line) < 3:
                continue
            
            # Skip if line is too long (likely not a name)
            if len(line) > 50:
                continue
            
            # Skip common headers and keywords
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in skip_keywords):
                continue
            
            # Skip if contains email or phone patterns
            if '@' in line or re.search(r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}', line):
                continue
            
            # Check if line matches name pattern
            for pattern in name_patterns:
                if pattern.match(line):
                    words = line.split()
                    # Name should be 2-4 words
                    if 2 <= len(words) <= 4:
                        # Additional validation: each word should be reasonable length
                        if all(2 <= len(word) <= 20 for word in words):
                            return line
        
        # Strategy 2: Look for lines with title case (2-4 words) - more lenient
        for line in lines[:20]:  # Increased search range
            line = line.strip()
            if not line or len(line) < 3 or len(line) > 50:
                continue
            
            words = line.split()
            if 2 <= len(words) <= 4:
                # Check if all words start with capital letter (title case)
                if all(word and word[0].isupper() for word in words):
                    # Skip if contains numbers, email, phone, or special chars
                    if not re.search(r'[0-9@#$%^&*()+\-]', line):
                        # Skip if contains skip keywords
                        if not any(keyword in line.lower() for keyword in skip_keywords):
                            # Additional check: words should be reasonable length
                            if all(2 <= len(word) <= 20 for word in words):
                                return line
        
        # Strategy 3: Look for name near email (often name appears just before email)
        email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        for i, line in enumerate(lines[:20]):
            if email_pattern.search(line):
                # Check lines before email (name often appears 0-2 lines before email)
                for j in range(max(0, i-2), i):
                    prev_line = lines[j].strip()
                    if prev_line and 3 <= len(prev_line) <= 50:
                        words = prev_line.split()
                        if 2 <= len(words) <= 4:
                            if all(word and word[0].isupper() for word in words):
                                if not re.search(r'[0-9@#$%^&*()+\-]', prev_line):
                                    if not any(kw in prev_line.lower() for kw in skip_keywords):
                                        if all(2 <= len(word) <= 20 for word in words):
                                            return prev_line
        
        return None
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text"""
        text_lower = text.lower()
        found_skills = []
        
        # Look for skills section
        skills_section_patterns = [
            r'skills?\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|projects|$)',
            r'technical\s+skills?\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|projects|$)',
            r'core\s+skills?\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|projects|$)',
        ]
        
        skills_text = ""
        for pattern in skills_section_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                skills_text = match.group(1)
                break
        
        # If no skills section found, search entire text
        if not skills_text:
            skills_text = text
        
        # Extract skills using keyword matching
        for skill in self.skill_keywords:
            # Match whole words only
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, skills_text, re.IGNORECASE):
                found_skills.append(skill.title())
        
        # Also look for comma/pipe separated skills
        skills_lines = re.findall(r'skills?\s*:?\s*([^\n]+)', text, re.IGNORECASE)
        for line in skills_lines:
            # Split by common delimiters
            items = re.split(r'[,|•·\-\n]', line)
            for item in items:
                item = item.strip()
                if len(item) > 2 and len(item) < 50:
                    # Check if it looks like a skill (no numbers, reasonable length)
                    if not re.search(r'^\d+', item) and item.lower() not in ['and', 'or', 'the', 'a']:
                        if item not in found_skills:
                            found_skills.append(item)
        
        return list(set(found_skills))[:30]  # Limit to 30 unique skills
    
    def extract_education(self, text: str) -> Optional[str]:
        """Extract education information"""
        education_patterns = [
            r'education\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|skills|projects|$)',
            r'qualification\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|skills|projects|$)',
            r'academic\s+background\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|skills|projects|$)',
        ]
        
        for pattern in education_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                education = match.group(1).strip()
                # Clean up - take first 200 chars
                education = re.sub(r'\s+', ' ', education)
                return education[:200] if len(education) > 200 else education
        
        # Look for degree patterns
        degree_patterns = [
            r'\b(b\.?s\.?|b\.?e\.?|b\.?tech|bachelor|m\.?s\.?|m\.?e\.?|m\.?tech|master|ph\.?d|doctorate)\b[^\n]{0,100}',
            r'\b(be|btech|mtech|ms|phd|mba|bsc|msc)\b[^\n]{0,100}',
        ]
        
        for pattern in degree_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                return ', '.join(matches[:3])
        
        return None
    
    def extract_experience(self, text: str) -> Optional[str]:
        """Extract work experience information"""
        experience_patterns = [
            r'experience\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|education|skills|projects|$)',
            r'work\s+experience\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|education|skills|projects|$)',
            r'employment\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|education|skills|projects|$)',
        ]
        
        for pattern in experience_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                experience = match.group(1).strip()
                # Clean up - take first 300 chars
                experience = re.sub(r'\s+', ' ', experience)
                return experience[:300] if len(experience) > 300 else experience
        
        # Look for years of experience
        years_pattern = r'(\d+)\s*\+?\s*years?\s*(?:of\s*)?experience'
        match = re.search(years_pattern, text, re.IGNORECASE)
        if match:
            return f"{match.group(1)} years of experience"
        
        return None
    
    def extract_projects(self, text: str) -> Optional[str]:
        """Extract projects information"""
        project_patterns = [
            r'projects?\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|skills|$)',
            r'key\s+projects?\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|skills|$)',
        ]
        
        for pattern in project_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                projects = match.group(1).strip()
                projects = re.sub(r'\s+', ' ', projects)
                return projects[:300] if len(projects) > 300 else projects
        
        return None
    
    def extract_summary(self, text: str) -> Optional[str]:
        """Extract summary/objective"""
        summary_patterns = [
            r'summary\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|skills|projects|$)',
            r'objective\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|skills|projects|$)',
            r'profile\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|skills|projects|$)',
            r'about\s*:?\s*(.+?)(?:\n\n|\n[A-Z]|experience|education|skills|projects|$)',
        ]
        
        for pattern in summary_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                summary = match.group(1).strip()
                summary = re.sub(r'\s+', ' ', summary)
                return summary[:250] if len(summary) > 250 else summary
        
        return None
    
    def extract_info_from_pdf(self, pdf_path: Path) -> Dict[str, Optional[str]]:
        """Extract all information from a PDF file"""
        logger.info(f"Processing: {pdf_path.name}")
        
        text = self.extract_text_from_pdf(pdf_path)
        
        if not text.strip():
            logger.warning(f"No text extracted from {pdf_path.name}")
            return {
                'filename': pdf_path.name,
                'name': None,
                'email': None,
                'phone': None,
                'skills': None,
                'education': None,
                'experience': None,
                'projects': None,
                'summary': None,
                'status': 'Failed - No text extracted'
            }
        
        name = self.extract_name(text)
        email = self.extract_email(text)
        phone = self.extract_phone(text)
        skills = self.extract_skills(text)
        education = self.extract_education(text)
        experience = self.extract_experience(text)
        projects = self.extract_projects(text)
        summary = self.extract_summary(text)
        
        # Clean and format name and email
        if name:
            name = name.strip()
        if email:
            email = email.strip().lower()
        
        # Determine status based on name and email extraction
        if name and email:
            status = 'Success'
        elif email:
            status = 'Partial - No name found'
        elif name:
            status = 'Partial - No email found'
        else:
            status = 'Partial - No name or email found'
        
        result = {
            'filename': pdf_path.name,
            'name': name,
            'email': email,
            'phone': phone,
            'skills': ', '.join(skills) if skills else None,
            'education': education,
            'experience': experience,
            'projects': projects,
            'summary': summary,
            'status': status
        }
        
        logger.info(f"Extracted from {pdf_path.name}: Name={name}, Email={email}, Skills={len(skills)}")
        
        return result
    
    def process_all_pdfs(self) -> List[Dict[str, Optional[str]]]:
        """Process all PDFs in the pdf folder, or scan pdf folder if pdf is empty"""
        pdf_files = list(self.pdf_folder.glob("*.pdf"))
        processing_from_scan = False
        
        # If no PDFs in pdf folder, check scan pdf folder
        if not pdf_files:
            logger.info(f"No PDF files found in {self.pdf_folder}, checking {self.processed_folder}...")
            pdf_files = list(self.processed_folder.glob("*.pdf"))
            if pdf_files:
                logger.info(f"Found {len(pdf_files)} PDF(s) in {self.processed_folder}, processing them...")
                processing_from_scan = True
        
        if not pdf_files:
            logger.warning(f"No PDF files found in {self.pdf_folder} or {self.processed_folder}")
            return []
        
        logger.info(f"Found {len(pdf_files)} PDF file(s) to process")
        
        results = []
        for pdf_path in pdf_files:
            try:
                result = self.extract_info_from_pdf(pdf_path)
                results.append(result)
                
                # Only move if processing from pdf folder (not already in scan pdf)
                if not processing_from_scan:
                    destination = self.processed_folder / pdf_path.name
                    # Handle duplicate names
                    if destination.exists():
                        base_name = pdf_path.stem
                        extension = pdf_path.suffix
                        counter = 1
                        while destination.exists():
                            destination = self.processed_folder / f"{base_name}_copy{counter}{extension}"
                            counter += 1
                    shutil.move(str(pdf_path), str(destination))
                    logger.info(f"Moved {pdf_path.name} to {self.processed_folder}")
                else:
                    logger.info(f"Processed {pdf_path.name} (already in {self.processed_folder})")
                
            except Exception as e:
                logger.error(f"Error processing {pdf_path.name}: {e}")
                results.append({
                    'filename': pdf_path.name,
                    'name': None,
                    'email': None,
                    'phone': None,
                    'skills': None,
                    'education': None,
                    'experience': None,
                    'projects': None,
                    'summary': None,
                    'status': f'Error: {str(e)}'
                })
        
        return results
    
    def save_to_csv(self, results: List[Dict[str, Optional[str]]]):
        """Save extracted data to CSV file with Name and Email as priority columns"""
        if not results:
            logger.warning("No results to save")
            return
        
        # Check if CSV exists and has headers
        file_exists = self.output_csv.exists() and not self.overwrite_csv
        
        mode = 'w' if self.overwrite_csv else 'a'
        
        with open(self.output_csv, mode, newline='', encoding='utf-8') as csvfile:
            # Reorder fieldnames: filename, name, email first (priority columns)
            fieldnames = ['filename', 'name', 'email', 'phone', 'skills', 'education', 
                         'experience', 'projects', 'summary', 'status']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            if not file_exists:
                writer.writeheader()
            
            for result in results:
                # Ensure name and email are properly formatted
                if result.get('name'):
                    result['name'] = result['name'].strip()
                if result.get('email'):
                    result['email'] = result['email'].strip().lower()
                writer.writerow(result)
        
        logger.info(f"Saved {len(results)} record(s) to {self.output_csv}")
    
    def run(self):
        """Main execution method"""
        logger.info("Starting resume extraction process...")
        
        results = self.process_all_pdfs()
        
        if results:
            self.save_to_csv(results)
            
            # Print summary
            successful = sum(1 for r in results if r.get('email'))
            logger.info(f"\n{'='*50}")
            logger.info(f"Processing complete!")
            logger.info(f"Total PDFs processed: {len(results)}")
            logger.info(f"Successfully extracted emails: {successful}")
            logger.info(f"Results saved to: {self.output_csv}")
            logger.info(f"Processed PDFs moved to: {self.processed_folder}")
            logger.info(f"{'='*50}")
        else:
            logger.warning("No PDFs were processed")


def main():
    """Main entry point"""
    import sys
    overwrite = '--overwrite' in sys.argv or '-o' in sys.argv
    extractor = ResumeExtractor(overwrite_csv=overwrite)
    extractor.run()


if __name__ == "__main__":
    main()

