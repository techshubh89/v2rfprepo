"""Output schema for RFP analysis: summaries and presales checklist."""
import json
from typing import Any


def get_output_schema() -> dict:
    """Return the expected JSON structure for the LLM."""
    return {
        "executive_summary": "string",
        "scope_summary": "string",
        "vendor_expectation_summary": "string",
        "technical_requirement_summary": "string",
        "commercial_requirement_summary": "string",
        "presales_checklist": {
            "submission_deadlines": "list of {date, time, description}",
            "portal": "string (URL or portal name)",
            "submission_format": "physical | online | both",
            "mandatory_documents": "list of document names",
            "checklist_of_required_documents": "list of all required documents",
            "commercial_pricing_format": "string (e.g. BOQ, fixed price)",
            "bank_guarantees_or_similar": "string or list of details",
            "penalties": "string or list of penalty details",
            "eligibility_criteria": "string or list",
            "pre_bid_meeting": "string if mentioned",
            "clarification_deadline": "string if mentioned",
        },
    }


def parse_extraction_response(raw: str) -> dict[str, Any]:
    """Parse LLM response into structured dict. Handles markdown code blocks."""
    text = raw.strip()
    if "```json" in text:
        start = text.find("```json") + 7
        end = text.find("```", start)
        text = text[start:end] if end > start else text[start:]
    elif "```" in text:
        start = text.find("```") + 3
        end = text.find("```", start)
        text = text[start:end] if end > start else text[start:]
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    # Try to fix common issues
    text = text.replace(",\n}", "\n}").replace(",\n]", "\n]")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {
            "executive_summary": raw[:2000] if raw else "",
            "scope_summary": "",
            "vendor_expectation_summary": "",
            "technical_requirement_summary": "",
            "commercial_requirement_summary": "",
            "presales_checklist": {
                "submission_deadlines": [],
                "portal": "",
                "submission_format": "",
                "mandatory_documents": [],
                "checklist_of_required_documents": [],
                "commercial_pricing_format": "",
                "bank_guarantees_or_similar": "",
                "penalties": "",
                "eligibility_criteria": "",
                "pre_bid_meeting": "",
                "clarification_deadline": "",
            },
        }
