# Repository contents (complete package for GitHub)

This list is the full Streamlit package. Upload all of it to GitHub.

```
rfp-agent/
├── app.py                    # Streamlit app (entry point for Streamlit Cloud)
├── config.py                 # Config: LLM provider, API keys, paths
├── requirements.txt          # Python dependencies
├── packages.txt             # Optional system packages for cloud
├── .gitignore
├── .env.example              # Example env vars (no secrets)
├── README.md
├── DEPLOY.md                 # Deploy with GitHub + Streamlit Cloud
├── GITHUB_WITHOUT_TERMINAL.md # Put on GitHub without using Terminal
├── REPO_CONTENTS.md          # This file
├── SIMPLE_RUN.md             # Local run steps
├── TESTING.md                # QA / testing notes
├── run_terminal.py           # Terminal-only run (local)
├── check_env.py              # Environment check (local)
├── run.sh                    # Shell launcher (local)
├── .streamlit/
│   └── config.toml           # Streamlit server config
├── parsers/
│   ├── __init__.py
│   ├── pdf_parser.py
│   ├── pdf_ocr.py
│   ├── docx_parser.py
│   └── excel_parser.py
└── extraction/
    ├── __init__.py
    ├── llm_client.py
    ├── prompts.py
    └── schema.py
```

**Do not upload:**  
- `.env` (if you have one — it’s in .gitignore)  
- `venv/` or `__pycache__/`  
- `rfp_analysis.json` (output file)

**Streamlit Cloud needs:**  
- `app.py` at repo root  
- `requirements.txt` at repo root  
- Secrets: `GROQ_API_KEY`, `LLM_PROVIDER=groq`
