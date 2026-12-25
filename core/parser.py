import pdfplumber
from docx import Document


def read_pdf(file) -> str:
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def read_docx(file) -> str:
    doc = Document(file)
    return "\n".join(p.text for p in doc.paragraphs)


def read_txt(file) -> str:
    return file.read().decode("utf-8", errors="ignore")


def parse_resume(file, filename: str) -> str:
    """Return clean text from a PDF, DOCX or TXT resume."""
    name = filename.lower()
    if name.endswith(".pdf"):
        text = read_pdf(file)
    elif name.endswith(".docx"):
        text = read_docx(file)
    elif name.endswith(".txt"):
        text = read_txt(file)
    else:
        raise ValueError(f"Unsupported file type: {filename}")

    # collapse extra blank lines
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)