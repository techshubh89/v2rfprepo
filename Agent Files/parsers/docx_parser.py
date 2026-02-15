"""Extract text from DOCX files."""
from pathlib import Path

try:
    from docx import Document
    _DOCX_AVAILABLE = True
except ImportError:
    _DOCX_AVAILABLE = False


def extract_text_from_docx(file_path: str, filename: str = "") -> str:
    """Extract paragraphs and tables from DOCX."""
    if not _DOCX_AVAILABLE:
        return f"[DOCX: {filename}] python-docx not installed.\n"
    path = Path(file_path)
    if not path.exists():
        return ""
    label = f"[DOCX: {filename or path.name}]\n\n"
    parts = []
    try:
        doc = Document(file_path)
        for p in doc.paragraphs:
            if p.text.strip():
                parts.append(p.text)
        for table in doc.tables:
            for row in table.rows:
                parts.append(" | ".join(str(c.text or "").strip() for c in row.cells))
        return label + "\n\n".join(parts) if parts else label + "(No content)"
    except Exception as e:
        return label + f"(Error: {e})"
