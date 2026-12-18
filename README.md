# HCL InterviewPro AI

> "Practice Smarter. Speak Confidently. Crack Your HCL Interview."

An AI-powered interview preparation platform built specifically for final-year engineering students preparing for **HCL Technologies .NET Developer** technical interviews.

> **Disclaimer:** Questions in this application are realistic **practice questions** created from common .NET Developer job requirements, publicly available interview preparation topics, and standard technical interview patterns. They are **not** official or leaked HCL interview questions.

---

## Architecture Overview

```
hcl-interviewpro-ai/
├── backend/                          # Python FastAPI REST API + Gemini AI + SQLite
│   ├── .env.example                  # Environment variables template (API key stays server-side)
│   ├── requirements.txt              # Python dependencies
│   ├── app/
│   │   ├── main.py                   # FastAPI entrypoint, CORS, routers, health check
│   │   ├── core/
│   │   │   └── config.py             # Pydantic settings (reads .env securely)
│   │   ├── db/
│   │   │   ├── database.py           # SQLite connection & schema initialization (PG-ready)
│   │   │   └── seed_data.py          # Realistic .NET Developer practice question bank
│   │   ├── services/
│   │   │   └── gemini_service.py     # Gemini API question generation & contextual evaluation
│   │   └── api/
│   │       ├── interview.py          # Voice interview session start, answer, evaluate, end
│   │       ├── mocktest.py           # Mock test generation, submission, scoring, explanations
│   │       ├── questions.py          # Filterable question bank CRUD/search
│   │       └── analytics.py          # Dashboard stats, topic performance, weak-topic engine
│   └── tests/
│       └── test_api.py               # Automated API smoke tests
├── frontend/                         # React.js + Vite + Tailwind CSS
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── main.jsx
│       ├── App.jsx
│       ├── index.css
│       ├── context/
│       │   └── ThemeContext.jsx      # Dark/Light theme persistence
│       ├── hooks/
│       │   ├── useSpeechRecognition.js
│       │   └── useSpeechSynthesis.js
│       ├── services/
│       │   └── api.js                # Typed API client pointing to FastAPI backend
│       └── pages/
│           ├── Dashboard.jsx
│           ├── VoiceInterview.jsx
│           ├── MockTest.jsx
│           ├── QuestionBank.jsx
│           ├── Performance.jsx
│           └── Settings.jsx
└── README.md
```

---

## Quick Start

### 1. Backend Setup (FastAPI + SQLite + Gemini)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env and set GEMINI_API_KEY=your_gemini_api_key_here

uvicorn app.main:app --reload --port 8000
```

Interactive API docs will be available at `http://localhost:8000/docs`.

### 2. Frontend Setup (React + Vite + Tailwind)

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. Vite proxies `/api` requests to the FastAPI backend on port `8000`.

### 3. Security Notes

- **Gemini API key** is stored exclusively on the backend in `.env` and never exposed to the React frontend bundle.
- **Voice recordings** are never stored on disk or transmitted as raw audio; speech-to-text runs via the browser's Web Speech API and only transcribed text is sent when you submit an answer.
- **Database** uses SQLite by default (`data/interviewpro.db`). To migrate to PostgreSQL, replace `DATABASE_URL` in `.env` and update the driver wrapper in `app/db/database.py`.
- **Optional Auth**: Add JWT bearer middleware in `app/core/config.py` / `app/main.py` if deploying for multi-user cohorts.
