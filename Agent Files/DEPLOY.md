# Deploy RFP Analysis Agent with GitHub + Streamlit Cloud

One complete Streamlit package. Deploy in a few steps.

**No Terminal?** Use **[GITHUB_WITHOUT_TERMINAL.md](GITHUB_WITHOUT_TERMINAL.md)** — create the repo on GitHub and upload the folder via the website or Cursor’s “Publish to GitHub.”

---

## 1. Put this app on GitHub

- **Without Terminal:** See **[GITHUB_WITHOUT_TERMINAL.md](GITHUB_WITHOUT_TERMINAL.md)** (GitHub website upload or Cursor Source Control).
- **With Terminal:** Create an empty repo `rfp-agent` on GitHub, then:
  ```bash
  cd /path/to/rfp-agent
  git init && git add . && git commit -m "RFP Analysis Agent"
  git branch -M main
  git remote add origin https://github.com/YOUR_USERNAME/rfp-agent.git
  git push -u origin main
  ```

---

## 2. Deploy on Streamlit Community Cloud

1. Go to **[share.streamlit.io](https://share.streamlit.io)** and sign in with GitHub.
2. Click **"New app"**.
3. Choose:
   - **Repository:** `YOUR_USERNAME/rfp-agent`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Click **"Advanced settings"** and add **Secrets** (required for the free LLM):

   ```toml
   GROQ_API_KEY = "your-groq-api-key"
   LLM_PROVIDER = "groq"
   ```

   Get a free API key at **[console.groq.com](https://console.groq.com)** (sign up, create API key).
5. Click **"Deploy"**. Wait a few minutes. Your app will be at `https://YOUR_APP_NAME.streamlit.app`.

---

## 3. What runs in the cloud

- **LLM:** Groq (free tier) — set `LLM_PROVIDER=groq` and `GROQ_API_KEY` in app secrets.
- **Documents:** Users **upload** PDF/DOCX/Excel/CSV in the app. There is no local “sample folder” on Streamlit Cloud.
- **OCR:** Scanned PDFs may need extra system packages; for text PDFs and Excel, the default build is enough.

---

## 4. Optional secrets

| Secret | When to use |
|--------|-------------|
| `GROQ_API_KEY` | Free cloud LLM (recommended for deploy) |
| `LLM_PROVIDER` | `groq` for cloud, `ollama` for local |
| `OPENAI_API_KEY` | If you prefer OpenAI; set `LLM_PROVIDER=openai` |

---

## 5. Repo layout (what you push)

```
rfp-agent/
├── app.py              # Streamlit entry (required)
├── config.py
├── requirements.txt    # Python deps (required)
├── packages.txt        # Optional system deps
├── .streamlit/
│   └── config.toml
├── parsers/
├── extraction/
├── README.md
├── DEPLOY.md
└── .gitignore
```

You’re done. Share the Streamlit app URL with your team for testing.
