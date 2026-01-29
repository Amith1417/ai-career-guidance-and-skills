import PyPDF2
import re

def parse_resume(file_path):
    text = ""
    try:
        with open(file_path, 'rb') as f:
            pdf_reader = PyPDF2.PdfReader(f)
            for page in pdf_reader.pages:
                text += page.extract_text()
    except Exception as e:
        return {"error": str(e)}

    # Basic extraction logic
    skills_db = ['Python', 'Java', 'SQL', 'Machine Learning', 'Data Analysis', 'Web Development', 'React', 'Flask', 'Communication', 'Management', 'Accounting', 'Finance', 'Marketing']
    
    found_skills = []
    for skill in skills_db:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
            found_skills.append(skill)
            
    return {
        "text_summary": text[:500] + "...", # First 500 chars
        "extracted_skills": found_skills
    }
