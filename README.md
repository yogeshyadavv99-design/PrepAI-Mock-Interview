# 🎯 PrepAI – AI Mock Interview Simulator

**PrepAI** is a local, privacy-first AI mock interview simulator built with **Python**, **Streamlit**, **Pandas**, and **Ollama (`qwen2.5:3b`)**. It generates role-specific interview questions, evaluates user responses across technical and communication dimensions, and tracks performance progression over time—without relying on paid external APIs.

---

## ✨ Key Features

- **Role & Level Question Generation:** Generates 5 tailored practical and conceptual interview questions based on selected Job Role (*Python Developer, Java Developer, Data Scientist, Machine Learning Engineer, Web Developer, Software Engineer*), Experience Level (*Beginner, Intermediate, Advanced*), and Interview Category (*Technical, Behavioral, Mixed*).
- **Automated AI Answer Evaluation:** Evaluates submitted answers using structured prompt engineering and outputs **Technical Knowledge**, **Communication**, and **Overall** scores out of 10, along with strengths, weaknesses, improvement tips, and an ideal sample answer.
- **Persistent Performance Dashboard:** Automatically parses numeric scores, logs every attempt to `data/interview_history.csv`, and visualizes average metrics and score progression across sessions.
- **100% Local LLM Inference:** Runs completely offline after initial model setup via Ollama (`qwen2.5:3b`), eliminating API key management and per-request costs.

---

## 🏗️ Tech Stack & Architecture

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend / UI** | Streamlit | Interactive web interface, session state management, and analytics dashboard |
| **Local LLM Engine** | Ollama (`qwen2.5:3b`) | On-device question generation and answer evaluation |
| **Backend & Parsing** | Python (`re`) | Modular prompt orchestration and regex-based question/score extraction |
| **Data Persistence** | Pandas + CSV | Logging interview attempts and computing historical performance metrics |

**Workflow:**
`User Input (Streamlit UI)` → `modules/questions.py (Ollama Qwen 2.5)` → `Answer Submission` → `modules/evaluator.py (Scoring & Feedback)` → `data/interview_history.csv` → `Performance Dashboard`

---

## 📁 Project Structure

```text
AI_Mock_Interview_Simulator/
├── app.py                     # Main Streamlit application & Performance Dashboard
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── .gitignore                 # Excludes venv, local secrets, and cache files
├── modules/
│   ├── questions.py           # AI interview question generator and parser
│   └── evaluator.py           # AI answer evaluator and regex score extractor
└── data/
    └── interview_history.csv  # Persistent log of interview scores and attempts