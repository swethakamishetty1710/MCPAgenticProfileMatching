# AI Hiring Agent using LangGraph

## Project Overview

AI Hiring Agent is an intelligent multi-stage recruitment assistant built using LangGraph, LangChain, OpenAI, and ChromaDB.

The system automates candidate screening using:
- AI-powered requirement extraction
- RAG-based semantic resume search
- Multi-round candidate screening
- Explainable ranking
- Conversational refinement
- Hire/No-Hire recommendations

The application allows recruiters to interact naturally with the system using conversational queries like:

- "Find React developers with AWS"
- "Compare top 3 candidates"
- "Why did John rank higher than Jane?"
- "Only show candidates with leadership experience"

The project demonstrates agentic workflows, stateful orchestration, retrieval augmented generation (RAG), and explainable AI hiring pipelines.

---

# Features

## Conversational Hiring Assistant

Supports natural language queries:
- Find candidates by skills
- Compare candidates
- Ask ranking explanations
- Refine requirements dynamically

---

## Requirement Extraction

Automatically extracts:
- Must-have skills
- Nice-to-have skills
- Experience requirements
- Leadership requirements
- Cloud skills
- Job roles

---

## RAG-Based Resume Search

Uses:
- OpenAI Embeddings
- ChromaDB vector database
- Semantic similarity search

to retrieve the best matching resumes.

---

## Multi-Round Screening

### Round 1 Screening
- Fast filtering from large candidate pool
- Skill and experience matching

### Round 2 Deep Analysis
- Leadership evaluation
- Architecture exposure
- Cloud expertise
- Project complexity analysis

### Final Recommendation
- Strong Hire
- Hire
- Borderline
- No Hire

---

## Explainability Engine

Generates:
- Candidate strengths
- Skill gaps
- Improvement suggestions
- Ranking explanations

---

## Candidate Comparison

Supports:
- Side-by-side comparison
- Head-to-head analysis
- Ranking justification

---

## Human-in-the-Loop Feedback

Recruiters can:
- Adjust requirements
- Refine criteria
- Re-run rankings dynamically

---

# Architecture

## High-Level Workflow

```text
START
   ↓
User Query / JD Input
   ↓
Intent Detection
   ↓
Requirement Extraction
   ↓
RAG Resume Search
   ↓
Round 1 Screening
   ↓
Top Candidate Selection
   ↓
Round 2 Deep Analysis
   ↓
Final Ranking
   ↓
Explainability Generation
   ↓
Candidate Comparison
   ↓
Hire / No-Hire Recommendation
   ↓
Human Feedback Loop
   ↓
END
```

---

# State Machine Diagram

```text
                    ┌─────────────────────┐
                    │        START        │
                    └─────────┬───────────┘
                              │
                              ▼
               ┌──────────────────────────┐
               │   User Query / JD Input  │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │     Intent Detection     │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │  Extract Requirements    │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │     RAG Resume Search    │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │    Round 1 Screening     │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │    Round 2 Deep Analysis │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │      Final Ranking       │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │    Explainability Layer  │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │ Hire / No-Hire Decision  │
               └─────────┬────────────────┘
                         │
                         ▼
               ┌──────────────────────────┐
               │ Human Feedback Loop      │
               └─────────┬────────────────┘
                         │
                         ▼
                    ┌─────────┐
                    │   END   │
                    └─────────┘
```

---

# Tech Stack

| Component | Technology |
|---|---|
| Workflow Orchestration | LangGraph |
| LLM Framework | LangChain |
| LLM Model | OpenAI GPT-4o |
| Vector Database | ChromaDB |
| Embeddings | OpenAI Embeddings |
| Frontend UI | Streamlit |
| Retrieval Method | RAG |
| Programming Language | Python |
| Resume Storage | Text Files |
| Semantic Search | Vector Similarity |

---

# Project Structure

```text
AgenticProfileMatching/
│
├── app.py
├── ingest_resumes.py
├── requirements.txt
│
├── data/
│   ├── resumes/
│   │   ├── strong_match/
│   │   ├── medium_match/
│   │   ├── weak_match/
│   │   └── borderline/
│   │
│   └── jobs/
│
├── graph/
│   ├── graph_builder.py
│   ├── state.py
│   └── nodes.py
│
├── tools/
│   ├── rag_search.py
│   ├── requirement_extractor.py
│   ├── compare_candidates.py
│   ├── interview_questions.py
│   └── report_generator.py
│
├── vector_db/
│
└── README.md
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repo_url>
cd AgenticProfileMatching
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure OpenAI API Key

Create `.env`

```env
OPENAI_API_KEY=your_api_key
```

---

## 5. Ingest Resumes into ChromaDB

```bash
python ingest_resumes.py
```

Expected Output:

```text
Loaded 103 resumes
ChromaDB created successfully
```

---

# Running the Application

```bash
streamlit run app.py --server.runOnSave false
```

Application opens in browser:

```text
http://localhost:8501
```

---

# Example Queries

```text
Find React developers with AWS
```

```text
Find Java developers with Spring Boot
```

```text
Compare top 3 candidates
```

```text
Why did Candidate A rank higher than Candidate B?
```

```text
Only show candidates with leadership experience
```

---

# Test Scenarios

## Scenario 1 — React Hiring

Input:
```text
Find React developers with AWS
```

Expected:
- Top React candidates retrieved
- Ranked by skill match

---

## Scenario 2 — Java Backend Screening

Input:
```text
Find Java developers with Spring Boot and Microservices
```

Expected:
- Backend candidates retrieved
- Leadership candidates ranked higher

---

## Scenario 3 — AI Engineer Search

Input:
```text
Find AI engineers with LangChain and RAG experience
```

Expected:
- AI-focused candidates retrieved
- Deep analysis generated

---

## Scenario 4 — Candidate Comparison

Input:
```text
Compare top 3 candidates
```

Expected:
- Side-by-side candidate comparison
- Strengths and gaps identified

---

## Scenario 5 — Explainability

Input:
```text
Why did Candidate X rank higher than Candidate Y?
```

Expected:
- Ranking justification
- Skill comparison
- Experience analysis

---

# Demo Video

The demo video covers:
- Project architecture
- LangGraph workflow
- Resume ingestion
- RAG retrieval
- Conversational queries
- Candidate ranking
- Explainability
- Human feedback loop

Recommended Duration:
- 5 to 6 minutes

---

# Future Improvements

- PDF resume parsing
- LinkedIn profile integration
- Multi-agent recruiter workflows
- ATS integration
- Real-time interview scheduling
- Bias detection and fairness analysis
- Advanced candidate scoring models
- Voice-enabled recruiter assistant
- Hybrid retrieval (BM25 + Vector Search)
- Production deployment on cloud

---

# Key Highlights

- Stateful LangGraph orchestration
- Multi-stage AI hiring workflow
- RAG-powered semantic search
- Explainable AI recommendations
- Conversational recruiter assistant
- Human-in-the-loop refinement
- Production-style architecture

---

# Author

Swetha Kamishetty
