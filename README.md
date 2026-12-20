# TASHI — Foundation Build 0.1.0

TASHI is an adaptive learning and software-engineering companion. This first milestone is deliberately small: a responsive dashboard served by a FastAPI backend.

## 1. Requirements

- Windows 10/11
- Python installed
- VS Code
- Internet connection for the first dependency installation

## 2. Open the project

1. Extract `TASHI_starter.zip`.
2. Open the extracted `TASHI_starter` folder in VS Code.
3. Open **Terminal → New Terminal**.

## 3. Create a virtual environment

In the VS Code terminal (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt in VS Code and run:

```cmd
.venv\Scripts\activate.bat
```

## 4. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Run TASHI

```powershell
uvicorn app.main:app --reload
```

Open this address in your browser:

- Dashboard: http://127.0.0.1:8000
- API health check: http://127.0.0.1:8000/api/health
- Interactive API documentation: http://127.0.0.1:8000/docs

Stop the server with `Ctrl + C`.

## 6. What is implemented

- Responsive dashboard layout
- TASHI identity and short splash screen
- Navigation placeholders for future modules
- FastAPI application
- Backend health endpoint
- Mobile-friendly layout

## 7. What is intentionally not implemented yet

- User accounts and authentication
- MySQL persistence
- LLM / agent integration
- Timetable and syllabus import
- Academic calendar version management
- Adaptive scheduling and notifications

We will implement these in small, testable milestones. The dashboard currently contains no fabricated progress statistics.

## 8. Git setup (after installing Git)

Check whether Git is installed:

```powershell
git --version
```

If the command is not recognised, install Git for Windows from https://git-scm.com/downloads/win, then reopen VS Code.

After installation:

```powershell
git init
git add .
git commit -m "Create TASHI foundation"
```

Create a GitHub repository named `TASHI` and connect it using the repository URL GitHub gives you:

```powershell
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Do not paste passwords or access tokens into source code.
