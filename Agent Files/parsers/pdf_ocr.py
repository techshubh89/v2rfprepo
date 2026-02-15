"""Extract text from scanned PDFs using OCR (pdf2image + pytesseract)."""
from pathlib import Path

try:
    from pdf2image import convert_from_path
    from PIL import Image
    import pytesseract
    _OCR_AVAILABLE = True
except ImportError:
    _OCR_AVAILABLE = False


def extract_text_from_scanned_pdf(file_path: str, filename: str = "") -> str:
    """Use OCR when native PDF text is missing or minimal."""
    if not _OCR_AVAILABLE:
        return f"[PDF: {filename}] OCR not available (install pdf2image, pytesseract, Pillow).\n"
    path = Path(file_path)
    if not path.exists():
        return ""
    label = f"[PDF (scanned): {filename or path.name}]\n\n"
    try:
        images = convert_from_path(file_path, dpi=200)
        texts = []
        for i, img in enumerate(images):
            text = pytesseract.image_to_string(img)
            if text.strip():
                texts.append(f"--- Page {i + 1} ---\n{text}")
        return label + "\n\n".join(texts) if texts else label + "(OCR produced no text)"
    except Exception as e:
        return label + f"(OCR failed: {e})"
