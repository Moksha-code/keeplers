# 🤖 Technical & Coding Research Agent

> An intelligent multi-agent research assistant built with LangGraph, Tavily, and Qdrant — designed for deep technical and coding research with citations, memory, and a clean UI.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Team & Module Breakdown](#team--module-breakdown)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Setup & Installation](#setup--installation)
- [Environment Variables](#environment-variables)
- [How to Run](#how-to-run)
- [Contributing (Team Guide)](#contributing-team-guide)
- [License](#license)

---

## 🧠 Overview

This project is a **Technical & Coding Research Agent** that can:

- Answer complex technical and coding questions using **web research**
- Run in **Quick Mode** (fast answers) or **Deep Mode** (thorough multi-source research)
- **Remember** user preferences and past research sessions using Qdrant vector memory
- Generate **citations** with titles, URLs, and snippets
- Display results in a clean **Streamlit UI** with cost + latency tracking

---

## 🏗️ Architecture

```
User Query
    │
    ▼
┌─────────────────────┐
│   LangGraph Agent   │  ← Person 1 (Orchestration)
│  (graph.py)         │
│  Quick / Deep Mode  │
└────────┬────────────┘
         │
    ┌────┴─────┐
    │          │
    ▼          ▼
┌────────┐  ┌──────────────┐
│ Memory │  │  Retrieval   │  ← Person 2 (Web Research)
│ Qdrant │  │  web_search  │
│        │  │  citations   │
│ Person3│  └──────────────┘
└────────┘
         │
         ▼
┌─────────────────────┐
│   Streamlit UI      │  ← Person 4 (Frontend)
│   ui/app.py         │
└─────────────────────┘
```

---

## 👥 Team & Module Breakdown

| Person | Role | Folder | Key Files |
|--------|------|--------|-----------|
| Person 1 | Agent Orchestration + LangGraph | `agent/` | `graph.py`, mode controller, fallback logic |
| Person 2 | Retrieval + Web Research + Citations | `retrieval/` | `web_search.py`, `citation_formatter.py`, `rank_sources.py` |
| Person 3 | Qdrant Memory + User Preferences | `memory/` | `qdrant_client.py`, `store.py`, `retrieve.py` |
| Person 4 | Frontend + Demo + Docs | `ui/` | `app.py`, `README.md`, `demo_script.md` |

---

## 📁 Project Structure

```
research-agent/
│
├── agent/                        # Person 1
│   ├── graph.py                  # Main LangGraph workflow
│   ├── mode_controller.py        # Quick vs Deep mode routing
│   └── fallback.py               # Error handling + retries
│
├── retrieval/                    # Person 2
│   ├── __init__.py
│   ├── web_search.py             # Multi-query Tavily search
│   ├── fetch_sources.py          # Fetch full page content
│   ├── extract_passages.py       # Extract relevant passages
│   ├── rank_sources.py           # Source quality filter + ranking
│   └── citation_formatter.py    # Generate citations
│
├── memory/                       # Person 3
│   ├── __init__.py
│   ├── qdrant_client.py          # Qdrant connection setup
│   ├── store.py                  # Store memories + preferences
│   └── retrieve.py               # Pull relevant memories
│
├── ui/                           # Person 4
│   ├── app.py                    # Streamlit UI
│   └── demo_script.md            # Demo walkthrough
│
├── test.py                       # Integration test (run this to test)
├── requirements.txt              # All dependencies
├── .env.example                  # Sample environment variables
├── .gitignore                    # Ignore .env and __pycache__
└── README.md                     # This file
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Agent Framework | [LangGraph](https://github.com/langchain-ai/langgraph) |
| Web Search | [Tavily API](https://tavily.com) |
| Vector Memory | [Qdrant](https://qdrant.tech) |
| LLM | OpenAI GPT-4 / Claude |
| Frontend | [Streamlit](https://streamlit.io) |
| Language | Python 3.10+ |

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-team/research-agent.git
cd research-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root folder (copy from `.env.example`):

```env
TAVILY_API_KEY=your_tavily_key_here
OPENAI_API_KEY=your_openai_key_here
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=your_qdrant_key_if_cloud
```

> ⚠️ Never commit your `.env` file. It is already in `.gitignore`.

---

## 🚀 How to Run

### Run the test file (to verify retrieval works):

```bash
python test.py
```

### Run the Streamlit UI:

```bash
streamlit run ui/app.py
```

---

## 🤝 Contributing (Team Guide)

### Daily Workflow

1. **Pull latest changes** before starting work:
   ```bash
   git pull origin main
   ```

2. **Create your branch:**
   ```bash
   git checkout -b person2/retrieval-module
   ```

3. **Work only in your assigned folder** — don't touch other people's files.

4. **Push daily:**
   ```bash
   git add .
   git commit -m "feat: add citation formatter"
   git push origin person2/retrieval-module
   ```

5. **Person 1 merges all PRs** into `main`.

### Branch Naming Convention

| Person | Branch Name |
|--------|------------|
| Person 1 | `person1/agent-orchestration` |
| Person 2 | `person2/retrieval-module` |
| Person 3 | `person3/memory-qdrant` |
| Person 4 | `person4/frontend-ui` |

### How Modules Connect

Person 1's `graph.py` imports from everyone like this:

```python
from retrieval import multi_query_search, format_citations   # Person 2
from memory import retrieve_memory, store_memory             # Person 3
```

So keep your **function names and file names exactly as defined** — do not rename them.

---

## 📦 requirements.txt

```
langgraph
langchain
langchain-openai
tavily-python
requests
beautifulsoup4
qdrant-client
streamlit
python-dotenv
```

---

## 📄 .gitignore

```
.env
__pycache__/
*.pyc
.venv/
venv/
*.egg-info/
.DS_Store
```

---

## 📸 Demo

> Screenshots and demo video will be added by Person 4 before final submission.

---

## 📜 License

MIT License — free to use and modify.

---

<p align="center">Built with ❤️ for Hackathon 2025</p>
