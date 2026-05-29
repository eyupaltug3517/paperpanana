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
    pdf_path = r"c:\Users\eyupa\OneDrive\Masaüstü\PaperBanana\Combining Chaotic Transformations and Machine Learning Algorithms_ Evaluating Explainable Artificial Intelligence Model Performance[#1560237]-4258902 (1) (1).pdf"
    print(extract_text(pdf_path))
