from pathlib import Path
import pdfplumber


def load_resume(path: str) -> str:
    file = Path(path)

    if not file.exists():
        raise FileNotFoundError(path)

    if file.suffix.lower() == ".txt":
        return file.read_text(encoding="utf-8")

    if file.suffix.lower() == ".pdf":
        text = ""

        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        return text

    raise ValueError("Unsupported resume format")