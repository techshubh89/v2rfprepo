"""Prompts for RFP extraction. Tuned for RFPs and checklist/questionnaire attachments."""

SYSTEM_PROMPT = """You are an expert RFP analyst. Your task is to read tender/RFP documents and attached checklists (e.g. from Excel or PDF) and extract structured information.

Output ONLY valid JSON. No markdown outside a single code block. Use the exact keys given.
If information is not found, use empty string "" or empty list [].
For dates and times, preserve as stated (e.g. "15-Mar-2025", "5:00 PM IST").
Extract from both the main RFP text and any attached questionnaire/checklist tables."""

USER_PROMPT_TEMPLATE = """Analyze the following RFP and attached documents. Extract the required fields.

Documents:
---
{combined_text}
---

Return a single JSON object with these exact keys:

{schema_placeholder}

Return only the JSON object, no other text. Use double quotes for strings."""


def build_user_prompt(combined_text: str, max_chars: int = 95000) -> str:
    """Build user prompt with combined document text (truncate if too long)."""
    if len(combined_text) > max_chars:
        combined_text = combined_text[:max_chars] + "\n\n[Document truncated...]"
    schema = get_output_schema()
    schema_placeholder = (
        '"executive_summary": "<2-3 paragraph summary>",\n'
        '"scope_summary": "<scope of work>",\n'
        '"vendor_expectation_summary": "<what vendor must provide/qualify>",\n'
        '"technical_requirement_summary": "<technical specs, integration, security, etc>",\n'
        '"commercial_requirement_summary": "<pricing, payment, commercials>",\n'
        '"presales_checklist": {\n'
        '  "submission_deadlines": [{"date": "...", "time": "...", "description": "..."}],\n'
        '  "portal": "<URL or portal name>",\n'
        '  "submission_format": "<physical | online | both>",\n'
        '  "mandatory_documents": ["doc1", "doc2"],\n'
        '  "checklist_of_required_documents": ["item1", "item2"],\n'
        '  "commercial_pricing_format": "<BOQ/fixed/etc>",\n'
        '  "bank_guarantees_or_similar": "<details>",\n'
        '  "penalties": "<details>",\n'
        '  "eligibility_criteria": "<criteria>",\n'
        '  "pre_bid_meeting": "<if any>",\n'
        '  "clarification_deadline": "<if any>"\n'
        "}"
    )
    return USER_PROMPT_TEMPLATE.format(
        combined_text=combined_text,
        schema_placeholder=schema_placeholder,
    )
