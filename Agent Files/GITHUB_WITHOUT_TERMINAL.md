# Put this app on GitHub — no Terminal needed

Use the GitHub website and Cursor (or Finder) only.

---

## Step 1: Create a new repo on GitHub

1. Open a browser and go to **https://github.com**. Sign in.
2. Click the **+** (top right) → **New repository**.
3. Fill in:
   - **Repository name:** `rfp-agent`
   - **Description (optional):** RFP Analysis Agent – Streamlit
   - Leave **Public** selected.
   - Do **not** check "Add a README" or ".gitignore" (we already have them).
4. Click **Create repository**.

---

## Step 2: Upload the project folder

You’ll see a page that says "…or push an existing repository from the command line." Ignore that.

### Option A: Upload with Cursor (easiest)

1. In **Cursor**, open the folder: **File → Open Folder** → choose `rfp-agent` (e.g. `/Users/subhadeepmukherjee/rfp-agent`).
2. Click the **Source Control** icon in the left sidebar (or **View → Source Control**).
3. Click **"Publish to GitHub"** (or **"Initialize Repository"** then **"Publish to GitHub"**).
4. Choose **Public**, name the repo `rfp-agent`, and confirm. Cursor will create the repo and upload the files. No terminal needed.

### Option B: Upload via GitHub website (drag and drop)

1. On your new empty repo page on GitHub, click **"uploading an existing file"** (the link in the quick setup box).
2. Open **Finder** and go to: **Macintosh HD → Users → subhadeepmukherjee → rfp-agent**.
3. Select **all** of these (folders and files), then drag them into the GitHub browser window:
   - `app.py`
   - `config.py`
   - `requirements.txt`
   - `packages.txt`
   - `.gitignore`
   - `.env.example`
   - `README.md`
   - `DEPLOY.md`
   - `SIMPLE_RUN.md`
   - `GITHUB_WITHOUT_TERMINAL.md`
   - `TESTING.md`
   - `run_terminal.py`
   - `check_env.py`
   - `run.sh`
   - **Folder:** `.streamlit` (with `config.toml` inside)
   - **Folder:** `parsers` (with `__init__.py`, `pdf_parser.py`, `pdf_ocr.py`, `docx_parser.py`, `excel_parser.py`)
   - **Folder:** `extraction` (with `__init__.py`, `llm_client.py`, `prompts.py`, `schema.py`)
4. In the box at the bottom, add a commit message, e.g. **"RFP Analysis Agent – initial upload"**.
5. Click **Commit changes**.

If `.streamlit` or other folders don’t show in Finder (hidden files), press **Cmd + Shift + .** to show hidden items, or use Cursor’s **File → Open Folder** and drag from there.

---

## Step 3: Deploy on Streamlit Cloud

1. Go to **https://share.streamlit.io** and sign in with **GitHub**.
2. Click **New app**.
3. Set:
   - **Repository:** `YOUR_USERNAME/rfp-agent`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Open **Advanced settings** and add **Secrets**:
   ```toml
   GROQ_API_KEY = "paste-your-groq-key-here"
   LLM_PROVIDER = "groq"
   ```
   Get a free key at **https://console.groq.com** (Sign up → API Keys → Create).
5. Click **Deploy**. When it’s ready, your app will be at **https://something.streamlit.app**.

---

You’re done. No Terminal or Xcode tools required.
