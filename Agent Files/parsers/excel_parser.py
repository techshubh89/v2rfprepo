"""Extract text from Excel (xlsx, xls) and CSV for checklists/questionnaires."""
from pathlib import Path

import pandas as pd


def _sheet_to_text(df: pd.DataFrame, sheet_name: str) -> str:
    """Convert a DataFrame to readable text (markdown-like table)."""
    if df is None or df.empty:
        return ""
    return f"[Sheet: {sheet_name}]\n" + df.fillna("").to_string(index=False) + "\n\n"


def extract_text_from_excel(file_path: str, filename: str = "") -> str:
    """Extract all sheets from Excel; typical for checklist/questionnaire workbooks."""
    path = Path(file_path)
    if not path.exists():
        return ""
    label = f"[Excel: {filename or path.name}]\n\n"
    parts = [label]
    try:
        xl = pd.ExcelFile(file_path)
        for sheet in xl.sheet_names:
            df = pd.read_excel(xl, sheet_name=sheet, header=None)
            parts.append(_sheet_to_text(df, sheet))
    except Exception as e:
        parts.append(f"(Error: {e})")
    return "".join(parts)


def extract_text_from_csv(file_path: str, filename: str = "") -> str:
    """Extract CSV as table text."""
    path = Path(file_path)
    if not path.exists():
        return ""
    label = f"[CSV: {filename or path.name}]\n\n"
    try:
        df = pd.read_csv(file_path, header=None, encoding="utf-8", on_bad_lines="skip")
        return label + df.fillna("").to_string(index=False)
    except Exception as e:
        return label + f"(Error: {e})"
