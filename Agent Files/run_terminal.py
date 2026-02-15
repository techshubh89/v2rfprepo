#!/usr/bin/env python3
"""
Run RFP analysis from the terminal. No browser.
Usage: python3 run_terminal.py [folder_path]
  folder_path = folder with PDF/Excel/DOCX/CSV (default: from config SAMPLE_DOCS_PATH)
Output: prints summary to terminal and saves rfp_analysis.json in current directory.
"""
import json
import sys
from pathlib import Path

# Ensure project root is on path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import SAMPLE_DOCS_PATH
from parsers import parse_file
from extraction import extract_rfp


def main():
    if len(sys.argv) > 1:
        folder = Path(sys.argv[1]).resolve()
    elif SAMPLE_DOCS_PATH:
        folder = Path(SAMPLE_DOCS_PATH).resolve()
    else:
        print("Error: no folder specified. Set SAMPLE_DOCS_PATH or run: python3 run_terminal.py <folder_path>")
        sys.exit(1)
    if not folder.exists():
        print(f"Error: folder not found: {folder}")
        sys.exit(1)

    exts = ("*.pdf", "*.xlsx", "*.xls", "*.docx", "*.csv")
    files = []
    for ext in exts:
        files.extend(folder.glob(ext))

    if not files:
        print(f"No PDF/Excel/DOCX/CSV files in: {folder}")
        sys.exit(1)

    print(f"Found {len(files)} file(s). Parsing...")
    combined = []
    for f in sorted(files):
        try:
            text = parse_file(str(f), f.name)
            if text:
                combined.append(text)
                print(f"  OK: {f.name}")
        except Exception as e:
            print(f"  Skip {f.name}: {e}")

    if not combined:
        print("No text extracted from any file.")
        sys.exit(1)

    full_text = "\n\n".join(combined)
    print(f"Total characters: {len(full_text)}. Calling LLM (may take 1–2 min)...")

    try:
        result = extract_rfp(full_text)
    except Exception as e:
        print(f"Extraction failed: {e}")
        sys.exit(1)

    out_file = PROJECT_ROOT / "rfp_analysis.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"Saved: {out_file}")

    print("\n--- Executive summary ---")
    print((result.get("executive_summary") or "—")[:800])
    print("\n--- Presales checklist (summary) ---")
    pc = result.get("presales_checklist") or {}
    print("Portal:", pc.get("portal") or "—")
    print("Submission format:", pc.get("submission_format") or "—")
    print("Deadlines:", pc.get("submission_deadlines") or "—")
    print("\nFull output in:", out_file)


if __name__ == "__main__":
    main()
