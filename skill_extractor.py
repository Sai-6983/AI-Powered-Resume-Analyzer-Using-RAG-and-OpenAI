from extract_resume import extract_resume,pdf_path
from datetime import datetime

import re
skill_file=r'C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\data\skills.txt'
def load_skills(skill_file):
    with open(skill_file,"r") as file:
        l=[ line.lower().strip() for line in file]
    return l
#print(load_skills(skill_file))
        
def skill_extract(full_resume_text,skill_file):
    resume_text=full_resume_text.lower()
    skills=load_skills(skill_file)
    resume_text=re.sub(r"[-_]","",resume_text)
    
    found_skills=set()
    for skill in skills:
        pattern=rf"\b{re.escape(skill)}\b"
        if re.search(pattern,resume_text):
            found_skills.add(skill)
    return found_skills



def extract_experience(resume_text):
    """
    Extract total years of experience from resume text.
    """

    experience_patterns = [
        r'(\w+\s+\d{4})\s*[-–]\s*(Present|\w+\s+\d{4})',
    ]

    total_months = 0

    for pattern in experience_patterns:

        matches = re.finditer(
            pattern,
            resume_text,
            re.IGNORECASE
        )

        for match in matches:

            start_date_str = match.group(1)
            end_date_str = match.group(2)

            try:

                start_date = datetime.strptime(
                    start_date_str[:3],
                    "%b"
                )

                start_date = datetime.strptime(
                    start_date_str,
                    "%b %Y"
                )

                if end_date_str.lower() == "present":
                    end_date = datetime.today()
                else:
                    end_date = datetime.strptime(
                        end_date_str,
                        "%b %Y"
                    )

                months = (
                    (end_date.year - start_date.year) * 12
                    + end_date.month
                    - start_date.month
                )

                total_months += months

            except:
                pass

    total_years = round(total_months / 12, 1)

    return total_years