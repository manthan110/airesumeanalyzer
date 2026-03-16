import PyPDF2
import docx

def extract_text(file_path):
    if file_path.endswith('.pdf'):
        reader = PyPDF2.PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    elif file_path.endswith('.docx'):
        doc = docx.Document(file_path)
        return "\n".join(p.text for p in doc.paragraphs)

    return ""
