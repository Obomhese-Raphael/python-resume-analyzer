# AI Resume Analyzer 🤖📄

> **Intelligent resume optimization powered by LLMs — built to think like a Senior Technical Recruiter and pass modern ATS screening.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Groq-LLaMA--3.3--70B-F55036?style=flat)](https://groq.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?style=flat&logo=openai&logoColor=white)](https://openai.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat)](LICENSE)

---

## Overview

The **AI Resume Analyzer** is a full-stack developer resume optimizer that mimics the evaluation logic of a Senior Technical Recruiter combined with modern Applicant Tracking System (ATS) scoring algorithms. Upload your resume, provide a target job description, and receive actionable, metric-driven recommendations — instantly.

Built with Streamlit for a responsive UI and powered by either Groq's LLaMA 3.3 70B or OpenAI's GPT-4o-mini inference engines, the tool surfaces gaps, rewrites weak bullet points, and cross-references your tech stack against real-world expectations.

**Live Repository →** [github.com/Obomhese-Raphael/python-resume-analyzer](https://github.com/Obomhese-Raphael/python-resume-analyzer)

---

## Features

### ATS Keyword Optimization
Scans your resume against a target job description and flags high-density technical keywords that are missing from your profile — the exact terms ATS filters look for before a human ever reads your document.

### Google X-Y-Z Bullet Point Rewriter
Automatically restructures passive, responsibility-focused experience descriptions into high-impact achievement statements using Google's proven accomplishment framework: *Accomplished [X] as measured by [Y], by doing [Z].*

### Tech Stack Alignment Analysis
Cross-references the technologies listed in your skills section against the actual depth demonstrated in your project descriptions. Flags conceptual inconsistencies — e.g. listing "AWS" with no cloud-related projects.

### Interactive Scoring Dashboard
Renders an instant, responsive feedback dashboard with category scores, keyword match rates, and prioritized improvement suggestions — all within a single browser tab.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend & Dashboard | [Streamlit](https://streamlit.io/) |
| Primary AI Engine | [Groq SDK](https://groq.com/) — `llama-3.3-70b-versatile` |
| Fallback AI Engine | [OpenAI API](https://platform.openai.com/) — `gpt-4o-mini` |
| Document Parsing | [PyPDF2](https://pypi.org/project/PyPDF2/) |
| Environment Config | [python-dotenv](https://pypi.org/project/python-dotenv/) |
| Project Metadata | PEP 621 compliant `pyproject.toml` |

---

## Project Structure

```text
resume_analyzer/
├── venv/                  # Isolated Python virtual environment
├── .env                   # Local API secret keys (Git-ignored)
├── .gitignore             # Excludes secrets and environment artifacts
├── .python-version        # Pinned interpreter version declaration
├── main.py                # Core Streamlit app and AI routing logic
├── pyproject.toml         # PEP 621 dependency schema and metadata
└── README.md              # Project documentation
```

---

## Local Setup

### Prerequisites

- Python **3.10 or higher** (tested on 3.14.0)
- A [Groq API key](https://console.groq.com/) and/or [OpenAI API key](https://platform.openai.com/api-keys)

---

### 1 — Clone the Repository

```bash
git clone https://github.com/Obomhese-Raphael/python-resume-analyzer.git
cd resume_analyzer
```

---

### 2 — Activate the Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

---

### 3 — Install Dependencies

**Option A — via requirements file:**
```bash
pip install -r requirements.txt
```

**Option B — direct install:**
```bash
pip install streamlit PyPDF2 groq python-dotenv openai
```

---

### 4 — Configure Environment Variables

Create a `.env` file in the project root and add your API credentials:

```env
GROQ_API_KEY=gsk_your_groq_key_here
OPENAI_API_KEY=sk-proj-your_openai_key_here
```

> **Note:** Never commit this file. It is already listed in `.gitignore`.

---

## Running the App

With your virtual environment active, start the Streamlit development server:

```bash
streamlit run main.py
```

The app will open automatically in your default browser at:

```
http://localhost:8501
```

---

## Security Guidelines

- **Never commit `.env` files** to version control. API keys exposed in public repositories are frequently scraped within minutes.
- **Exclude `/venv/`** from all Git commits. The virtual environment contains platform-specific binaries that inflate repository size and create cross-platform issues.
- Verify your `.gitignore` includes both entries before pushing to GitHub:

```gitignore
.env
venv/
```

---

## Contributing

Contributions, issues, and feature requests are welcome. Please open an issue first to discuss what you would like to change before submitting a pull request.

---

## License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

*Built with curiosity and caffeine · 2026*
