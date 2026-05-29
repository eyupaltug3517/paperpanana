import fitz  # PyMuPDF
import sys

def extract_text(pdf_path, output_path):
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Successfully wrote text to {output_path}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    pdf_path = r"c:\Users\eyupa\OneDrive\Masaüstü\PaperBanana\Combining Chaotic Transformations and Machine Learning Algorithms_ Evaluating Explainable Artificial Intelligence Model Performance[#1560237]-4258902 (1) (1).pdf"
    output_path = "pdf_content_chaotic_clean.txt"
    extract_text(pdf_path, output_path)
