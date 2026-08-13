"""
PDF Parser Module
Extracts text from PDF documents using pypdf / PyPDF2.
Designed for beginner readability with thorough error handling.
"""

import io
from typing import Tuple, Union


def extract_text_from_pdf(pdf_source: Union[str, bytes, io.BytesIO]) -> Tuple[str, int]:
    """
    Extracts text content and page count from a PDF file.

    Parameters:
        pdf_source (str | bytes | io.BytesIO): File path, raw bytes, or BytesIO object from Streamlit file uploader.

    Returns:
        tuple[str, int]: (extracted_text, total_pages)

    Raises:
        ValueError: If no text could be extracted or file is empty/invalid.
    """
    try:
        # Import pypdf (modern standard) or fallback to PyPDF2
        try:
            import pypdf as pdf_lib
        except ImportError:
            import PyPDF2 as pdf_lib

        # Prepare stream based on input type
        if isinstance(pdf_source, str):
            stream = open(pdf_source, "rb")
            should_close = True
        elif isinstance(pdf_source, bytes):
            stream = io.BytesIO(pdf_source)
            should_close = False
        elif hasattr(pdf_source, "read"):
            # Streamlit UploadedFile or BytesIO
            if hasattr(pdf_source, "seek"):
                pdf_source.seek(0)
            data = pdf_source.read()
            stream = io.BytesIO(data)
            should_close = False
        else:
            raise ValueError("Unsupported PDF input type.")

        try:
            reader = pdf_lib.PdfReader(stream)
            total_pages = len(reader.pages)

            if total_pages == 0:
                raise ValueError("The uploaded PDF has 0 pages.")

            extracted_pages_text = []
            for page_idx, page in enumerate(reader.pages):
                page_text = page.extract_text() or ""
                if page_text.strip():
                    extracted_pages_text.append(page_text.strip())

            full_text = "\n\n".join(extracted_pages_text)

            if not full_text.strip():
                raise ValueError(
                    "No text could be extracted from the PDF. It may be a scanned/image-only PDF."
                )

            return full_text, total_pages

        finally:
            if should_close:
                stream.close()

    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError(f"Failed to read PDF file: {str(e)}")
