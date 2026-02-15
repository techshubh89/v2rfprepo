#!/usr/bin/env python3
"""Check if the environment is ready to run the RFP agent."""
import sys

def check(name, ok, msg=None):
    if ok:
        print(f"  OK   {name}")
        return True
    print(f"  FAIL {name}" + (f" - {msg}" if msg else ""))
    return False

print("RFP Agent – environment check\n")

all_ok = True

# Python
all_ok &= check("Python 3", sys.version_info >= (3, 8), f"found {sys.version_info}")

# Dependencies
for mod, pkg in [("streamlit", "streamlit"), ("requests", "requests"), ("pandas", "pandas"), ("fitz", "PyMuPDF")]:
    try:
        __import__(mod)
        all_ok &= check(f"Package: {pkg}", True)
    except ImportError:
        all_ok &= check(f"Package: {pkg}", False, f"Run: python3 -m pip install {pkg}")

# Ollama
try:
    import requests
    r = requests.get("http://127.0.0.1:11434/api/tags", timeout=2)
    all_ok &= check("Ollama API (localhost:11434)", r.status_code == 200)
    if r.status_code == 200:
        data = r.json()
        models = data.get("models", [])
        names = [m.get("name", "") for m in models]
        if names:
            print(f"        Models: {', '.join(names)}")
        else:
            print("        Run: ollama run llama3.2")
except Exception as e:
    all_ok &= check("Ollama API (localhost:11434)", False, f"Start Ollama first. {e}")

print()
if all_ok:
    print("All checks passed. You can run:")
    print("  Terminal only:  python3 run_terminal.py")
    print("  With browser:   python3 -m streamlit run app.py")
else:
    print("Fix the items above, then try again.")
    sys.exit(1)
