import PyPDF2
from docx import Document 

def extract_pdf(file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(file)
    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text.strip()

def extract_docx(file):
    doc = Document(file)
    return "\\n".join([para.text for para in doc.paragraphs])

def extract_text(file):
    return file.read().decode("utf-8")