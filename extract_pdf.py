import fitz  # PyMuPDF
import sys

def extract_text(pdf_path):
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    pdf_path = r"c:\Users\eyupa\OneDrive\Masaüstü\PaperBanana\A Comparative Study of Classical and Quantum Neural1.pdf"
    print(extract_text(pdf_path))
