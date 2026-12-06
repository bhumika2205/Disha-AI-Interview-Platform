
import re

from app.utils.skill_catalog import ROLE_SKILLS


# Collect all unique skills from the role catalogue.
# Longer skill names are checked first.
ALL_SKILLS = sorted(
    {
        skill
        for skills in ROLE_SKILLS.values()
        for skill in skills
    },
    key=len,
    reverse=True
)


# ---------------------------------
# SKILL IDENTIFICATION
# ---------------------------------

def identify_skills(resume_text: str) -> list:

    found_skills = []

    text = resume_text.lower()

    for skill in ALL_SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(found_skills)


# ---------------------------------
# JOB ROLE MATCHING
# ---------------------------------

def match_job_role(found_skills: list, role: str) -> dict:

    if role not in ROLE_SKILLS:
        raise ValueError("Unsupported job role.")

    required_skills = ROLE_SKILLS[role]

    found_skills_lower = {
        skill.lower() for skill in found_skills
    }

    matched_skills = [
        skill
        for skill in required_skills
        if skill.lower() in found_skills_lower
    ]

    missing_skills = [
        skill
        for skill in required_skills
        if skill.lower() not in found_skills_lower
    ]

    match_percentage = round(
        len(matched_skills) / len(required_skills) * 100,
        2
    )

    return {
        "role": role,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }
