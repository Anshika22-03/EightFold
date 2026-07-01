import re
from models.candidate import Candidate

EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
PHONE_REGEX = r"(\+91[- ]?)?[6-9]\d{9}"


def parse_resume(text: str) -> Candidate:

    email = None
    phone = None

    email_match = re.search(EMAIL_REGEX, text)
    if email_match:
        email = email_match.group()

    phone_match = re.search(PHONE_REGEX, text)
    if phone_match:
        phone = phone_match.group()

    lines = [x.strip() for x in text.splitlines() if x.strip()]
    name = lines[0] if lines else None

    skills = []

    skill_keywords = [
        "Python",
        "Java",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "TensorFlow",
        "Git",
        "Docker",
        "Flask",
        "FastAPI",
    ]

    for skill in skill_keywords:
        if skill.lower() in text.lower():
            skills.append(skill)

    education = None
    experience = None

    edu_match = re.search(
        r"(Bachelor.*|B\.Tech.*|M\.Tech.*|Master.*)",
        text,
        re.IGNORECASE,
    )

    if edu_match:
        education = edu_match.group()

    exp_match = re.search(
        r"Experience:(.*)",
        text,
        re.IGNORECASE,
    )

    if exp_match:
        experience = exp_match.group(1).strip()

    return Candidate(
        name=name,
        email=email,
        phone=phone,
        skills=skills,
        education=education,
        experience=experience,
    )