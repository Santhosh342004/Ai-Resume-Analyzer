from pypdf import PdfReader

def extract_text_from_pdf(file_path):
    try:
        reader = PdfReader(file_path)

        extracted_text = ""

        for page in reader.pages:
            extracted_text += page.extract_text() or ""
            extracted_text += "\n"

        if not extracted_text.strip():
            raise ValueError("No readable text found in PDF")

        return extracted_text

    except Exception as e:
        raise ValueError(f"PDF extraction failed: {str(e)}")