"""Extract text from text-based PDFs using PyMuPDF and pdfplumber (for tables)."""
import fitz
import pdfplumber
from pathlib import Path


def extract_text_from_pdf(file_path: str, filename: str = "") -> str:
    """Extract text from PDF. Tries PyMuPDF first, supplements with pdfplumber tables."""
    path = Path(file_path)
    if not path.exists():
        return ""
    label = f"[PDF: {filename or path.name}]\n\n"
    parts = []

    # Primary text via PyMuPDF
    try:
        doc = fitz.open(file_path)
        for i in range(len(doc)):
            page = doc[i]
            text = page.get_text()
            if text.strip():
                parts.append(f"--- Page {i + 1} ---\n{text}")
        doc.close()
    except Exception:
        pass

    # Add table content from pdfplumber where useful
    try:
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                tables = page.extract_tables()
                for t in tables:
                    if t and any(any(cell for cell in row) for row in t):
                        table_text = "\n".join(" | ".join(str(c or "") for c in row) for row in t)
                        parts.append(f"--- Page {i + 1} (Table) ---\n{table_text}")
    except Exception:
        pass

    combined = "\n\n".join(parts) if parts else ""
    return label + combined if combined else label + "(No text extracted)"
