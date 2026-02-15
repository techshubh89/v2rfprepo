"""Configuration for RFP Agent. Uses env vars for API keys."""
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# LLM: "ollama" (local) | "groq" (free cloud) | "openai" (paid)
# For GitHub/Streamlit Cloud deploy: set LLM_PROVIDER=groq and GROQ_API_KEY in app secrets.
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

# Ollama (local)
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

# Groq (free tier, good for cloud deploy) - get key at https://console.groq.com
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

# OpenAI (optional)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# Sample documents path (local only; leave unset for cloud - use uploads only)
SAMPLE_DOCS_PATH = os.getenv("SAMPLE_DOCS_PATH", "")

# Extraction
MAX_TEXT_LENGTH = 100_000
CHUNK_OVERLAP = 200
