from models.candidate import Candidate, CandidateProfile


CSV_CONF = 0.80
RESUME_CONF = 0.95


def choose(csv_value, resume_value):
    if resume_value:
        return resume_value, RESUME_CONF

    if csv_value:
        return csv_value, CSV_CONF

    return None, 0.0


def merge(csv_candidate: Candidate,
          resume_candidate: Candidate) -> CandidateProfile:

    if csv_candidate.email and resume_candidate.email:
        if csv_candidate.email != resume_candidate.email:
            raise ValueError("Email mismatch")

    elif csv_candidate.phone and resume_candidate.phone:
        if csv_candidate.phone != resume_candidate.phone:
            raise ValueError("Phone mismatch")

    confidence = {}

    name, confidence["name"] = choose(
        csv_candidate.name,
        resume_candidate.name,
    )

    email, confidence["email"] = choose(
        csv_candidate.email,
        resume_candidate.email,
    )

    phone, confidence["phone"] = choose(
        csv_candidate.phone,
        resume_candidate.phone,
    )

    education, confidence["education"] = choose(
        csv_candidate.education,
        resume_candidate.education,
    )

    experience, confidence["experience"] = choose(
        csv_candidate.experience,
        resume_candidate.experience,
    )

    skills = list(
        sorted(
            set(csv_candidate.skills + resume_candidate.skills)
        )
    )

    confidence["skills"] = 0.90 if skills else 0.0

    return CandidateProfile(
        candidate=Candidate(
            name=name,
            email=email,
            phone=phone,
            skills=skills,
            education=education,
            experience=experience,
        ),
        confidence=confidence,
    )