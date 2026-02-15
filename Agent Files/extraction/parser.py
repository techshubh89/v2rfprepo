from __future__ import annotations

import io
from typing import Optional

def _read_pdf_pypdf(file_bytes: bytes) -> str:
    try:
        from pypdf import PdfReader
    except Exception:
        return ""
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        parts = []
        for page in reader.pages:
            try:
                parts.append(page.extract_text() or "")
            except Exception:
                parts.append("")
        return "\n\n".join([p for p in parts if p])
    except Exception:
        return ""

def _read_pdf_pdfplumber(file_bytes: bytes) -> str:
    try:
        import pdfplumber
    except Exception:
        return ""
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            parts = []
            for page in pdf.pages:
                try:
                    parts.append(page.extract_text() or "")
                except Exception:
                    parts.append("")
        return "\n\n".join([p for p in parts if p])
    except Exception:
        return ""

def _read_docx(file_bytes: bytes) -> str:
    try:
        from docx import Document
    except Exception:
        return ""
    try:
        doc = Document(io.BytesIO(file_bytes))
        parts = [p.text for p in doc.paragraphs if (p.text or "").strip()]
        return "\n".join(parts)
    except Exception:
        return ""

def parse_file(file_bytes: bytes, filename: str) -> str:
    """Parse common RFP file formats into plain text.

    Supported: PDF, DOCX, TXT/MD.
    Returns extracted text (may be empty if parsing fails).
    """
    name = (filename or "").lower()

    if name.endswith(".pdf"):
        text = _read_pdf_pypdf(file_bytes)
        if not text.strip():
            text = _read_pdf_pdfplumber(file_bytes)
        return text.strip()

    if name.endswith(".docx"):
        return _read_docx(file_bytes).strip()

    # text-like
    if name.endswith((".txt", ".md", ".csv")):
        try:
            return file_bytes.decode("utf-8", errors="ignore").strip()
        except Exception:
            return ""

    # default: best-effort utf-8
    try:
        return file_bytes.decode("utf-8", errors="ignore").strip()
    except Exception:
        return ""
