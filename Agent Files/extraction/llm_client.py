from __future__ import annotations

import json
from typing import Any, Dict, Optional

from config import LLM_PROVIDER, OPENAI_API_KEY, GROQ_API_KEY, OLLAMA_BASE_URL, OLLAMA_MODEL, OPENAI_MODEL, GROQ_MODEL
from .prompts import build_system_prompt, build_user_prompt
from .schema import RFPExtractionResult

def _safe_json_loads(s: str) -> Dict[str, Any]:
    try:
        return json.loads(s)
    except Exception:
        # Try to salvage JSON that may be wrapped in code fences
        s2 = s.strip()
        if s2.startswith("```"):
            s2 = s2.strip("`")
            # remove possible language hint
            lines = s2.splitlines()
            if lines and lines[0].strip().lower() in {"json", "javascript", "js"}:
                s2 = "\n".join(lines[1:])
        try:
            return json.loads(s2)
        except Exception:
            return {"raw_response": s}

def call_openai(system_prompt: str, user_prompt: str, model: Optional[str] = None, temperature: float = 0.2) -> str:
    try:
        from openai import OpenAI
    except Exception as e:
        raise RuntimeError("openai package is not installed. Install it or switch provider.") from e

    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is missing. Set it in your environment or .env")

    client = OpenAI(api_key=OPENAI_API_KEY)
    chosen_model = model or OPENAI_MODEL
    resp = client.chat.completions.create(
        model=chosen_model,
        temperature=float(temperature),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    return resp.choices[0].message.content or ""

def call_groq(system_prompt: str, user_prompt: str, model: Optional[str] = None, temperature: float = 0.2) -> str:
    try:
        from groq import Groq
    except Exception as e:
        raise RuntimeError("groq package is not installed. Install it or switch provider.") from e

    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing. Set it in your environment or .env")

    client = Groq(api_key=GROQ_API_KEY)
    chosen_model = model or GROQ_MODEL
    resp = client.chat.completions.create(
        model=chosen_model,
        temperature=float(temperature),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    return resp.choices[0].message.content or ""

def call_ollama(system_prompt: str, user_prompt: str, model: Optional[str] = None, temperature: float = 0.2) -> str:
    # Ollama's python client is optional; use HTTP if available
    chosen_model = model or OLLAMA_MODEL
    try:
        import requests
    except Exception as e:
        raise RuntimeError("requests package is not installed. It's required for Ollama provider.") from e

    url = (OLLAMA_BASE_URL or "http://localhost:11434").rstrip("/") + "/api/chat"
    payload = {
        "model": chosen_model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "options": {"temperature": float(temperature)},
        "stream": False,
    }
    r = requests.post(url, json=payload, timeout=180)
    r.raise_for_status()
    data = r.json()
    # Ollama returns {"message":{"content":...}}
    return (data.get("message") or {}).get("content") or ""

def extract_rfp(
    full_text: str,
    provider: Optional[str] = None,
    model: Optional[str] = None,
    temperature: float = 0.2,
) -> RFPExtractionResult:
    """Run LLM extraction on already-parsed document text."""
    prov = (provider or LLM_PROVIDER or "openai").lower()
    system_prompt = build_system_prompt()
    user_prompt = build_user_prompt(full_text)

    if prov == "openai":
        raw = call_openai(system_prompt, user_prompt, model=model, temperature=temperature)
    elif prov == "groq":
        raw = call_groq(system_prompt, user_prompt, model=model, temperature=temperature)
    elif prov == "ollama":
        raw = call_ollama(system_prompt, user_prompt, model=model, temperature=temperature)
    else:
        raise RuntimeError(f"Unsupported LLM_PROVIDER: {prov}. Use openai, groq, or ollama.")

    data = _safe_json_loads(raw)
    # Validate/normalize with Pydantic; keep raw response if validation fails
    try:
        return RFPExtractionResult.model_validate(data)
    except Exception:
        # attach raw into a best-effort result
        fallback = {
            "executive_summary": "",
            "key_dates": {},
            "submission_details": {},
            "emd_details": {},
            "evaluation_weightage": {},
            "commercials": {},
            "reference_requirements": {},
            "required_documents": [],
            "checklist": [],
            "risks_and_gaps": [],
            "assumptions": [],
            "raw_response": raw,
        }
        # fill any matching keys from data
        if isinstance(data, dict):
            fallback.update({k: v for k, v in data.items() if k in fallback})
        return RFPExtractionResult.model_validate(fallback)
