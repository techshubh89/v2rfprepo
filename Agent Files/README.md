# RFP Analysis Agent

Extract **summaries** and a **presales checklist** from RFP/tender documents (PDF, scanned PDF, DOCX) and attached checklists (Excel, CSV). Uses a **free local LLM** (Ollama + Llama) by default; OpenAI is optional.

**Simplest run (terminal only, no browser):** see **[SIMPLE_RUN.md](SIMPLE_RUN.md)** — run `python3 run_terminal.py` and get `rfp_analysis.json`.

**Deploy to the web (GitHub + Streamlit Cloud):** see **[DEPLOY.md](DEPLOY.md)**. **No Terminal?** Use **[GITHUB_WITHOUT_TERMINAL.md](GITHUB_WITHOUT_TERMINAL.md)** to upload the package via the GitHub website or Cursor.

## Features

- **Document parsing:** PDF (text + tables), scanned PDF (OCR), DOCX, Excel (xlsx/xls), CSV
- **Summaries:** Executive, Scope, Vendor expectations, Technical requirements, Commercial requirements
- **Presales checklist:** Submission deadlines, portal, format, mandatory documents, pricing format, bank guarantees, penalties, eligibility, pre-bid meeting, clarification deadline
- **Export:** Download result as JSON

## Setup

### 1. Install Ollama (free LLM)

```bash
# macOS (Homebrew)
brew install ollama

# Or download from https://ollama.com
```

Start Ollama and pull a model:

```bash
ollama serve    # if not running as service
ollama run llama3.2
```

Keep `ollama run llama3.2` running in a terminal, or run Ollama as a background service.

### 2. Python environment

```bash
cd rfp-agent
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Optional: OCR for scanned PDFs

- **macOS:** `brew install tesseract`
- **Linux:** `sudo apt install tesseract-ocr` (or equivalent)

### 4. Sample documents (optional)

To use your sample RFPs and checklists from a folder, set:

```bash
export SAMPLE_DOCS_PATH="/path/to/your/AI Agent- RFP Doc"
```

Or create a `.env` file:

```
SAMPLE_DOCS_PATH=/Users/subhadeepmukherjee/Desktop/AI Agent- RFP Doc
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.2
```

## Run

```bash
streamlit run app.py
```

Open the URL shown (e.g. http://localhost:8501). Upload RFP PDFs and Excel/CSV checklists, or enable "Use sample documents from folder" to analyze files in `SAMPLE_DOCS_PATH`, then click **Analyze RFP**.

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `ollama` | `ollama` (local), `groq` (free cloud), or `openai` |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama API URL |
| `OLLAMA_MODEL` | `llama3.2` | Ollama model name |
| `GROQ_API_KEY` | — | Free at [console.groq.com](https://console.groq.com); use with `LLM_PROVIDER=groq` for cloud deploy |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` | Groq model |
| `OPENAI_API_KEY` | — | Required if `LLM_PROVIDER=openai` |
| `OPENAI_MODEL` | `gpt-4o-mini` | OpenAI model |
| `SAMPLE_DOCS_PATH` | — | Optional; local folder with RFP/Excel files (not used on Streamlit Cloud) |

## Project structure

```
rfp-agent/
├── app.py              # Streamlit UI
├── config.py           # Env-based config
├── requirements.txt
├── parsers/
│   ├── pdf_parser.py   # Text + tables
│   ├── pdf_ocr.py      # Scanned PDF
│   ├── docx_parser.py
│   └── excel_parser.py
└── extraction/
    ├── prompts.py      # LLM prompts
    ├── schema.py       # Output JSON shape
    └── llm_client.py   # Ollama / OpenAI
```

## Reference / training

The agent uses your sample documents in `SAMPLE_DOCS_PATH` when "Use sample documents from folder" is enabled. The same prompts and parsers are used for any uploaded RFP; no separate training step is required. For best results use Ollama with a model that follows instructions well (e.g. `llama3.2`, `mistral`).
