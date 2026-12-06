
import fitz  # PyMuPDF


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract text from an uploaded PDF resume.
    """

    pdf_document = fitz.open(
        stream=file_bytes,
        filetype="pdf"
    )

    extracted_text = ""

    for page in pdf_document:
        extracted_text += page.get_text()

    pdf_document.close()

    if not extracted_text.strip():
        raise ValueError("No readable text found in the PDF.")

    return extracted_text.strip()
