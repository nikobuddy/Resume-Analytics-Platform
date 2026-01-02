#!/usr/bin/env python3
"""
Flask Web Application for Resume Analytics Dashboard
Professional web-based analytics platform for resume data visualization.

Author: Nisarga Lokhande
GitHub: https://github.com/nikobuddy
LinkedIn: https://www.linkedin.com/in/nslokhande/
"""

from flask import Flask, render_template, jsonify, request
import csv
import json
import subprocess
import shutil
from pathlib import Path
from collections import Counter
from typing import List, Dict
import re
import os

app = Flask(__name__)
app.config['CSV_FILE'] = 'extracted_data.csv'

def load_resume_data() -> List[Dict]:
    """Load resume data from CSV file, remove duplicates, and sort"""
    csv_file = Path(app.config['CSV_FILE'])
    if not csv_file.exists():
        return []
    
    resumes = []
    seen_filenames = set()
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            filename = row.get('filename', '').strip()
            
            # Skip duplicates based on filename
            if filename and filename not in seen_filenames:
                seen_filenames.add(filename)
                resumes.append(row)
    
    # Sort resumes: first by status (Success > Partial > Failed), then by name
    def sort_key(resume):
        status = resume.get('status', '').lower()
        name = resume.get('name', '').lower()
        
        # Status priority: Success = 0, Partial = 1, Failed = 2
        if 'success' in status:
            status_priority = 0
        elif 'partial' in status:
            status_priority = 1
        else:
            status_priority = 2
        
        return (status_priority, name)
    
    resumes.sort(key=sort_key)
    
    return resumes

def parse_skills(skills_str: str) -> List[str]:
    """Parse skills string into list"""
    if not skills_str:
        return []
    
    # Split by comma, semicolon, or pipe
    skills = re.split(r'[,;|]', skills_str)
    return [s.strip() for s in skills if s.strip()]

def get_all_skills(resumes: List[Dict]) -> List[str]:
    """Extract all skills from all resumes"""
    all_skills = []
    for resume in resumes:
        skills = parse_skills(resume.get('skills', ''))
        all_skills.extend(skills)
    return all_skills

def get_analytics(resumes: List[Dict]) -> Dict:
    """Calculate comprehensive analytics from resume data"""
    if not resumes:
        return {
            'total_resumes': 0,
            'with_email': 0,
            'with_phone': 0,
            'with_skills': 0,
            'with_education': 0,
            'with_experience': 0,
            'with_projects': 0,
            'with_summary': 0,
            'top_skills': [],
            'skill_counts': {},
            'success_rate': 0,
            'status_distribution': {},
            'data_completeness': {},
            'avg_skills_per_resume': 0,
            'completeness_score': 0
        }
    
    total = len(resumes)
    with_email = sum(1 for r in resumes if r.get('email'))
    with_phone = sum(1 for r in resumes if r.get('phone'))
    with_skills = sum(1 for r in resumes if r.get('skills'))
    with_education = sum(1 for r in resumes if r.get('education'))
    with_experience = sum(1 for r in resumes if r.get('experience'))
    with_projects = sum(1 for r in resumes if r.get('projects'))
    with_summary = sum(1 for r in resumes if r.get('summary'))
    
    # Status distribution
    status_counter = Counter()
    for r in resumes:
        status = r.get('status', 'Unknown')
        if 'Success' in status:
            status_counter['Success'] += 1
        elif 'Partial' in status:
            status_counter['Partial'] += 1
        else:
            status_counter['Failed'] += 1
    
    # Get all skills and count them
    all_skills = get_all_skills(resumes)
    skill_counter = Counter(all_skills)
    top_skills = [{'skill': skill, 'count': count} for skill, count in skill_counter.most_common(20)]
    
    # Calculate average skills per resume
    total_skills_count = sum(len(parse_skills(r.get('skills', ''))) for r in resumes)
    avg_skills_per_resume = round(total_skills_count / total, 1) if total > 0 else 0
    
    # Data completeness score (percentage of fields filled)
    total_fields = total * 7  # name, email, phone, skills, education, experience, projects
    filled_fields = (
        sum(1 for r in resumes if r.get('name')) +
        with_email + with_phone + with_skills + 
        with_education + with_experience + with_projects
    )
    completeness_score = round((filled_fields / total_fields * 100) if total_fields > 0 else 0, 1)
    
    success_rate = (with_email / total * 100) if total > 0 else 0
    
    # Data completeness breakdown
    data_completeness = {
        'name': round((sum(1 for r in resumes if r.get('name')) / total * 100) if total > 0 else 0, 1),
        'email': round((with_email / total * 100) if total > 0 else 0, 1),
        'phone': round((with_phone / total * 100) if total > 0 else 0, 1),
        'skills': round((with_skills / total * 100) if total > 0 else 0, 1),
        'education': round((with_education / total * 100) if total > 0 else 0, 1),
        'experience': round((with_experience / total * 100) if total > 0 else 0, 1),
        'projects': round((with_projects / total * 100) if total > 0 else 0, 1)
    }
    
    return {
        'total_resumes': total,
        'with_email': with_email,
        'with_phone': with_phone,
        'with_skills': with_skills,
        'with_education': with_education,
        'with_experience': with_experience,
        'with_projects': with_projects,
        'with_summary': with_summary,
        'top_skills': top_skills,
        'skill_counts': dict(skill_counter),
        'success_rate': round(success_rate, 2),
        'status_distribution': dict(status_counter),
        'data_completeness': data_completeness,
        'avg_skills_per_resume': avg_skills_per_resume,
        'completeness_score': completeness_score
    }

@app.route('/')
def index():
    """Main dashboard page"""
    resumes = load_resume_data()
    analytics = get_analytics(resumes)
    return render_template('dashboard.html', resumes=resumes, analytics=analytics)

@app.route('/api/resumes')
def api_resumes():
    """API endpoint for resume data"""
    resumes = load_resume_data()
    return jsonify(resumes)

@app.route('/api/analytics')
def api_analytics():
    """API endpoint for analytics"""
    resumes = load_resume_data()
    analytics = get_analytics(resumes)
    return jsonify(analytics)

@app.route('/api/skills')
def api_skills():
    """API endpoint for skills data"""
    resumes = load_resume_data()
    all_skills = get_all_skills(resumes)
    skill_counter = Counter(all_skills)
    top_skills = [{'skill': skill, 'count': count} for skill, count in skill_counter.most_common(50)]
    return jsonify(top_skills)

@app.route('/api/reset', methods=['POST'])
def api_reset():
    """Reset: Move PDFs from scan pdf to pdf folder and clear CSV"""
    try:
        scan_folder = Path("scan pdf")
        pdf_folder = Path("pdf")
        csv_file = Path(app.config['CSV_FILE'])
        
        # Move PDFs back
        moved_count = 0
        if scan_folder.exists():
            pdf_files = list(scan_folder.glob("*.pdf"))
            pdf_folder.mkdir(exist_ok=True)
            
            for pdf_file in pdf_files:
                try:
                    destination = pdf_folder / pdf_file.name
                    # Handle duplicates
                    if destination.exists():
                        base_name = pdf_file.stem
                        extension = pdf_file.suffix
                        counter = 1
                        while destination.exists():
                            destination = pdf_folder / f"{base_name}_copy{counter}{extension}"
                            counter += 1
                    
                    shutil.move(str(pdf_file), str(destination))
                    moved_count += 1
                except Exception as e:
                    continue
        
        # Clear CSV file
        if csv_file.exists():
            csv_file.unlink()
        
        return jsonify({
            'success': True,
            'message': f'Reset complete: {moved_count} PDF(s) moved back to pdf folder',
            'moved_count': moved_count
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error during reset: {str(e)}'
        }), 500

@app.route('/api/start-analysis', methods=['POST'])
def api_start_analysis():
    """Start analysis: Run the resume extractor"""
    try:
        # Get the script directory
        script_dir = Path(__file__).parent
        
        # Run the extractor in the background
        result = subprocess.run(
            ['python3', str(script_dir / 'resume_extractor.py'), '--overwrite'],
            capture_output=True,
            text=True,
            timeout=3600,  # 1 hour timeout
            cwd=str(script_dir)  # Set working directory
        )
        
        if result.returncode == 0:
            # Reload data
            resumes = load_resume_data()
            analytics = get_analytics(resumes)
            
            return jsonify({
                'success': True,
                'message': 'Analysis completed successfully',
                'processed': len(resumes),
                'analytics': analytics
            })
        else:
            error_msg = result.stderr if result.stderr else result.stdout
            return jsonify({
                'success': False,
                'message': f'Analysis failed: {error_msg[:500]}'  # Limit error message length
            }), 500
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'message': 'Analysis timed out (exceeded 1 hour limit)'
        }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error during analysis: {str(e)}'
        }), 500

@app.route('/api/export-csv', methods=['GET'])
def api_export_csv():
    """Export CSV with only Name and Email columns, removing duplicates by email"""
    try:
        resumes = load_resume_data()
        
        # Remove duplicates based on email (case-insensitive)
        # For resumes without email, also deduplicate by name
        seen_emails = set()
        seen_names_no_email = set()
        unique_resumes = []
        
        for resume in resumes:
            email = resume.get('email', '').strip().lower() if resume.get('email') else None
            name = resume.get('name', '').strip().lower() if resume.get('name') else None
            
            if email and email != 'n/a':
                # Deduplicate by email
                if email not in seen_emails:
                    seen_emails.add(email)
                    unique_resumes.append({
                        'name': resume.get('name', 'N/A'),
                        'email': resume.get('email', 'N/A')
                    })
            elif name and name != 'n/a':
                # For resumes without email, deduplicate by name
                if name not in seen_names_no_email:
                    seen_names_no_email.add(name)
                    unique_resumes.append({
                        'name': resume.get('name', 'N/A'),
                        'email': 'N/A'
                    })
            else:
                # Include entries with neither name nor email (shouldn't happen, but handle it)
                unique_resumes.append({
                    'name': resume.get('name', 'N/A'),
                    'email': 'N/A'
                })
        
        # Create CSV content with proper escaping
        output = []
        output.append('Name,Email')
        for resume in unique_resumes:
            name = str(resume['name']).replace('"', '""')
            email = str(resume['email']).replace('"', '""')
            # Always quote fields to handle commas and special characters
            output.append(f'"{name}","{email}"')
        
        csv_content = '\n'.join(output)
        
        from flask import Response
        return Response(
            csv_content,
            mimetype='text/csv',
            headers={
                'Content-Disposition': f'attachment; filename=resume_contacts_{len(unique_resumes)}_unique.csv'
            }
        )
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Export failed: {str(e)}'
        }), 500

if __name__ == '__main__':
    import sys
    port = 5001 if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5001
    print(f"\n{'='*50}")
    print(f"Resume Analytics Dashboard")
    print(f"{'='*50}")
    print(f"Dashboard running at: http://localhost:{port}")
    print(f"Press Ctrl+C to stop the server")
    print(f"{'='*50}\n")
    app.run(debug=True, host='0.0.0.0', port=port)

