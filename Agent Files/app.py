"""
RFP Analysis Agent - Streamlit app.
Upload RFP PDFs, DOCX, Excel/CSV; get summaries and presales checklist.
"""
import json
import tempfile
from pathlib import Path

import streamlit as st

from config import LLM_PROVIDER, OLLAMA_MODEL, GROQ_MODEL, OPENAI_MODEL, SAMPLE_DOCS_PATH
from parsers import parse_file
from extraction import extract_rfp

st.set_page_config(page_title="RFP Analysis Agent", page_icon="📋", layout="wide")

st.title("📋 RFP Analysis Agent")
st.caption("Upload RFP documents (PDF, DOCX) and checklists (Excel, CSV). Get summaries and a presales checklist.")

# Optional: load sample docs from folder (local only; set SAMPLE_DOCS_PATH)
sample_path = Path(SAMPLE_DOCS_PATH).resolve() if SAMPLE_DOCS_PATH else None
sample_files = []
if sample_path and sample_path.exists():
    for ext in ("*.pdf", "*.xlsx", "*.xls", "*.docx", "*.csv"):
        sample_files.extend(sample_path.glob(ext))

def _llm_label():
    if LLM_PROVIDER == "groq":
        return f"Groq ({GROQ_MODEL})"
    if LLM_PROVIDER == "openai":
        return f"OpenAI ({OPENAI_MODEL})"
    return f"Ollama ({OLLAMA_MODEL})"

with st.sidebar:
    st.subheader("Settings")
    use_samples = st.checkbox("Use sample documents from folder", value=False, help=SAMPLE_DOCS_PATH or "Set SAMPLE_DOCS_PATH for local folder.")
    if use_samples and sample_files:
        st.info(f"Found {len(sample_files)} sample file(s). They will be analyzed when you click Analyze.")
    elif use_samples and not sample_files:
        st.warning("No PDF/Excel/DOCX/CSV in folder. Upload files below.")
    st.markdown("---")
    st.markdown("**LLM:** " + _llm_label())
    st.markdown("Cloud deploy: set `LLM_PROVIDER=groq` and `GROQ_API_KEY` in secrets.")

uploaded = st.file_uploader(
    "Upload RFP documents and checklists",
    type=["pdf", "docx", "doc", "xlsx", "xls", "csv"],
    accept_multiple_files=True,
)

def run_analysis():
    files_to_process = []
    if use_samples and sample_path and sample_path.exists():
        for f in sample_files:
            files_to_process.append((str(f), f.name))
    for u in (uploaded or []):
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(u.name).suffix) as tmp:
            tmp.write(u.getvalue())
            files_to_process.append((tmp.name, u.name))

    if not files_to_process:
        st.warning("Upload files and/or enable sample documents, then click Analyze.")
        return None

    combined = []
    with st.spinner("Parsing documents..."):
        for path, name in files_to_process:
            try:
                text = parse_file(path, name)
                if text:
                    combined.append(text)
            except Exception as e:
                st.error(f"Failed to parse {name}: {e}")
    if not combined:
        st.error("No text could be extracted from the uploaded files.")
        return None

    full_text = "\n\n".join(combined)
    st.success(f"Parsed {len(files_to_process)} file(s), {len(full_text):,} characters.")

    with st.spinner("Extracting summaries and checklist (LLM may take 1–2 min)..."):
        try:
            result = extract_rfp(full_text, model=model, temperature=temperature)
        except Exception as e:
            st.error(f"Extraction failed: {e}")
            return None

    return result

if st.button("Analyze RFP", type="primary"):
    result = run_analysis()
    if result is not None:
        st.session_state["rfp_result"] = result

if "rfp_result" not in st.session_state:
    st.info("Upload RFP documents and/or enable sample documents, then click **Analyze RFP**.")
    st.stop()

result = st.session_state["rfp_result"]

# Tabs: Summaries | Presales checklist | Raw JSON
tab1, tab2, tab3 = st.tabs(["Summaries", "Presales checklist", "Raw JSON"])

with tab1:
    st.subheader("Executive summary")
    st.write(result.get("executive_summary") or "—")
    st.subheader("Scope summary")
    st.write(result.get("scope_summary") or "—")
    st.subheader("Vendor expectation summary")
    st.write(result.get("vendor_expectation_summary") or "—")
    st.subheader("Technical requirement summary")
    st.write(result.get("technical_requirement_summary") or "—")
    st.subheader("Commercial requirement summary")
    st.write(result.get("commercial_requirement_summary") or "—")

with tab2:
    pc = result.get("presales_checklist") or {}
    st.subheader("Submission deadlines")
    deadlines = pc.get("submission_deadlines")
    if isinstance(deadlines, list) and deadlines:
        for d in deadlines:
            if isinstance(d, dict):
                st.write(f"**{d.get('description', 'Deadline')}:** {d.get('date', '')} {d.get('time', '')}")
            else:
                st.write(d)
    else:
        st.write(pc.get("submission_deadlines") or "—")

    st.subheader("Portal")
    st.write(pc.get("portal") or "—")
    st.subheader("Submission format")
    st.write(pc.get("submission_format") or "—")
    st.subheader("Mandatory documents")
    md = pc.get("mandatory_documents")
    if isinstance(md, list):
        for m in md:
            st.write(f"- {m}")
    else:
        st.write(md or "—")
    st.subheader("Checklist of required documents")
    crd = pc.get("checklist_of_required_documents")
    if isinstance(crd, list):
        for c in crd:
            st.write(f"- {c}")
    else:
        st.write(crd or "—")
    st.subheader("Commercial pricing format")
    st.write(pc.get("commercial_pricing_format") or "—")
    st.subheader("Bank guarantees or similar")
    st.write(pc.get("bank_guarantees_or_similar") or "—")
    st.subheader("Penalties")
    st.write(pc.get("penalties") or "—")
    st.subheader("Eligibility criteria")
    st.write(pc.get("eligibility_criteria") or "—")
    st.subheader("Pre-bid meeting")
    st.write(pc.get("pre_bid_meeting") or "—")
    st.subheader("Clarification deadline")
    st.write(pc.get("clarification_deadline") or "—")

with tab3:
    st.code(json.dumps(result, indent=2), language="json")
    st.download_button(
        "Download as JSON",
        data=json.dumps(result, indent=2),
        file_name="rfp_analysis.json",
        mime="application/json",
    )
