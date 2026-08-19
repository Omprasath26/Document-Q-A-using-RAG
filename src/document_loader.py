from pypdf import PdfReader
import re


def clean_text(text: str) -> str:

    text = text.strip()

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n\s*\n+", "\n\n", text)

    return text


def load_pdf(file_path: str):

    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            cleaned_text = clean_text(text)

            pages.append({
                "page": page_number,
                "text": cleaned_text
            })
            

    return pages