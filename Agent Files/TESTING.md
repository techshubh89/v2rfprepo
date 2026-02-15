# Testing the RFP Analysis Agent

## Portal URL (after starting the app)

| Where you're opening from | URL |
|---------------------------|-----|
| **Same machine** | **http://localhost:8501** |
| Other device on your network | http://\<your-machine-ip\>:8501 |

## How to start the portal

```bash
cd /Users/subhadeepmukherjee/rfp-agent
chmod +x run.sh
./run.sh
```

Or manually:

```bash
cd /Users/subhadeepmukherjee/rfp-agent
pip install -r requirements.txt   # first time only
streamlit run app.py
```

**Required:** Ollama must be running with a model (e.g. `ollama run llama3.2`) in another terminal, or the extraction step will fail.

## QA checklist

1. **Upload** – Add one or more PDF/DOCX/Excel/CSV files, or enable "Use sample documents from folder".
2. **Analyze** – Click "Analyze RFP". Wait for parsing and LLM extraction (1–2 min for large docs).
3. **Summaries** – Check Executive, Scope, Vendor, Technical, Commercial summaries.
4. **Presales checklist** – Check deadlines, portal, mandatory docs, pricing format, penalties, etc.
5. **Export** – Use "Raw JSON" tab and "Download as JSON" to verify structure.

When ready, use the portal to input your files and review the generated output for QA.
