import csv
from typing import Optional
from models.candidate import Candidate


def read_candidate(csv_path: str) -> Optional[Candidate]:

    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            return Candidate(
                name=row.get("name"),
                email=row.get("email"),
                phone=row.get("phone"),
                skills=[s.strip() for s in row.get("skills", "").split(",") if s],
                education=row.get("education"),
                experience=row.get("experience"),
            )

    return None