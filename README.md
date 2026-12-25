# AI Interview Simulator

Academic project developed for the **Informatique Appliquée à la Gestion II** module at EMAA Business School.

## Project information
- Student: SALMA MOUFTAKI
- Group: CM2-G1
- Academic year: 2026/2027
- Instructor: Dr. Lahbabi Youssef
- Technologies: Python, Streamlit, Ollama, HTML5 and CSS3
- AI model: qwen2.5:3b

## Overview
AI Interview Simulator is an educational application that simulates a professional interview. The user selects a professional field and experience level, receives an interview question, submits an answer and receives educational feedback.

## Project structure
- `05_Code_Source/`: application source code and dependencies
- `01_Presentation/`: project presentation
- `02_Poster/`: academic poster
- `03_Rapport_Pedagogique/`: pedagogical report
- `04_Rapport_Technique/`: technical report

## Requirements
- Python 3.12
- Ollama
- The `qwen2.5:3b` model

Install dependencies from the project root:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r 05_Code_Source\requirements.txt
ollama pull qwen2.5:3b
```

## Run the application

Make sure Ollama is running, then execute:

```powershell
.venv\Scripts\python.exe -m streamlit run 05_Code_Source\app.py
```

Open the local URL displayed by Streamlit, usually `http://localhost:8501`.

The application connects to Ollama at `http://127.0.0.1:11434`.

## Notes
- The virtual environment (`.venv`) is intentionally excluded from version control.
- AI-generated feedback is educational and should not be treated as a definitive professional hiring assessment.
