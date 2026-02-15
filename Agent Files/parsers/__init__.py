"""Document parsers for PDF, DOCX, Excel, CSV."""
from .pdf_parser import extract_text_from_pdf
from .pdf_ocr import extract_text_from_scanned_pdf
from .docx_parser import extract_text_from_docx
from .excel_parser import extract_text_from_excel, extract_text_from_csv


def parse_file(file_path: str, filename: str) -> str:
    """Route to appropriate parser by extension. Returns extracted text with section labels."""
    ext = (filename or "").lower().split(".")[-1]
    if ext == "pdf":
        try:
            text = extract_text_from_pdf(file_path, filename)
            if len(text.strip()) < 100 and "No text" not in text:
                text = extract_text_from_scanned_pdf(file_path, filename)
            return text
        except Exception:
            return extract_text_from_scanned_pdf(file_path, filename)
    if ext in ("docx", "doc"):
        return extract_text_from_docx(file_path, filename)
    if ext == "csv":
        return extract_text_from_csv(file_path, filename)
    if ext in ("xlsx", "xls"):
        return extract_text_from_excel(file_path, filename)
    return f"[Unknown type: {filename}]"
