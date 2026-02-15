# Simple way to run the RFP agent

Two options: **terminal only** (no browser) or **browser (localhost)**.

---

## Option A: Terminal only (simplest)

No browser. You run one command; the result is saved as `rfp_analysis.json` in the project folder.

### Step 1 – Open Terminal

### Step 2 – Go to the project

```bash
cd /Users/subhadeepmukherjee/rfp-agent
```

### Step 3 – Install dependencies (first time only)

```bash
python3 -m pip install -r requirements.txt
```

### Step 4 – Start Ollama (leave this terminal open)

```bash
ollama run llama3.2
```

Wait until you see `>>> send a message`. Leave this window open.

### Step 5 – Open a second terminal

New window or tab.

### Step 6 – In the second terminal, go to the project again

```bash
cd /Users/subhadeepmukherjee/rfp-agent
```

### Step 7 – Check that everything is ready (optional)

```bash
python3 check_env.py
```

If something fails, fix it (e.g. install a package, start Ollama). If all OK, go to Step 8.

### Step 8 – Run the analysis

```bash
python3 run_terminal.py
```

This uses the default folder: `Desktop/AI Agent- RFP Doc`. It will parse the files, call the LLM, and save **rfp_analysis.json** in `/Users/subhadeepmukherjee/rfp-agent/`.

To use a different folder:

```bash
python3 run_terminal.py "/path/to/your/rfp/folder"
```

### Step 9 – Open the result

Open **rfp_analysis.json** in the project folder (Cursor, TextEdit, or any editor) to see the full summary and presales checklist.

---

## Option B: Browser (localhost)

Same as before, but you get a web UI at http://localhost:8501.

### Steps 1–6

Same as Option A (Terminal, cd to project, install deps once, start Ollama in one terminal, second terminal, cd to project).

### Step 7 – Start the web app

In the **second** terminal:

```bash
python3 -m streamlit run app.py
```

### Step 8 – Open in browser

Go to: **http://localhost:8501**

Upload files or enable “Use sample documents from folder”, then click **Analyze RFP**.

---

## Quick reference

| What you want        | Command (in second terminal, after Ollama is running) |
|----------------------|--------------------------------------------------------|
| Terminal only, no UI | `python3 run_terminal.py`                              |
| Check environment    | `python3 check_env.py`                                |
| Web UI on localhost   | `python3 -m streamlit run app.py` → open http://localhost:8501 |

---

## If you see "xcode-select: No developer tools were found"

Your Mac’s built-in Python is asking for the **Command Line Tools** (not the full Xcode app). Do this once:

1. Open **Terminal** and run:
   ```bash
   xcode-select --install
   ```
2. A popup will appear: click **Install** and accept the license. Wait for the install to finish (a few minutes).
3. Close and reopen Terminal, then run again:
   ```bash
   cd /Users/subhadeepmukherjee/rfp-agent
   python3 run_terminal.py
   ```

No need to install the full Xcode app from the App Store—only the **Command Line Tools** are required.
