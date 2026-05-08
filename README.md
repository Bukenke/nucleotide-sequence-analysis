# Nucleotide Sequence Analysis App

A simple web app built with **HTML, CSS, and Python (Flask)** for analyzing DNA/RNA sequences.

## Features

- Sequence length
- Base composition (A/T/U/G/C)
- GC content percentage
- Reverse complement
- RNA transcript
- Protein translation preview

## Run locally

1. Create a virtual environment:
   - Windows PowerShell: `python -m venv .venv`
2. Activate it:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Start the app:
   - `python app.py`
5. Open in browser:
   - `http://127.0.0.1:5000`

## Deploy with GitHub + Render

### 1) Push project to GitHub

Run in your project folder:

```powershell
git init
git add .
git commit -m "Build nucleotide sequence analysis app"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

### 2) Deploy on Render

1. Go to [Render Dashboard](https://dashboard.render.com/).
2. Click **New +** -> **Blueprint**.
3. Connect your GitHub account and select this repository.
4. Render will detect `render.yaml` automatically.
5. Click **Apply** / **Create Resources**.
6. Wait for build + deploy to finish.
7. Open the generated Render URL.

### 3) Future updates

- Push new commits to GitHub:
  - `git add .`
  - `git commit -m "your update"`
  - `git push`
- Render auto-deploys each push (because `autoDeploy: true` in `render.yaml`).
