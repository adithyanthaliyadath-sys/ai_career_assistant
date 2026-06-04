import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:

        # preserve layout better
        text += page.get_text("text")

    doc.close()

    return text