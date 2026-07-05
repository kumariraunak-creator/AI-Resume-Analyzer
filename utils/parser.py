from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from a text-based PDF resume.
    """

    reader = PdfReader(uploaded_file)
    extracted_pages = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            extracted_pages.append(page_text)

    return "\n".join(extracted_pages).strip()