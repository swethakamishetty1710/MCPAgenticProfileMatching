# Agentic Profile Matching System with MCP Integration

## Project Overview

This project implements an Agentic AI-powered Resume Matching System using LangGraph, Retrieval-Augmented Generation (RAG), ChromaDB, and the Model Context Protocol (MCP).

The system analyzes job requirements, retrieves matching candidate resumes from a vector database, performs ranking and comparison, generates interview questions, and provides hiring recommendations.

As part of this milestone, the project was refactored to use MCP-based filesystem access instead of direct file system operations, enabling standardized tool interfaces and cleaner architecture.

---

# Learning Objectives Achieved

* Understanding Model Context Protocol (MCP)
* Replacing custom filesystem tools with MCP resources
* Implementing JSON-RPC 2.0 communication
* Building a production-style MCP server
* Integrating LangGraph agents with MCP clients
* Supporting resource discovery and configuration management

---

# System Architecture

```text
                    User Query
                         |
                         v
                matching_agent.py
                         |
                         v
                 LangGraph Workflow
                         |
                         v
                  graph/nodes.py
                         |
                         v
                     MCP Client
                         |
                  JSON-RPC Request
                         |
                         v
            filesystem_mcp_server.py
                         |
         ---------------------------------
         |               |               |
         v               v               v
    list_resumes   read_resume    batch_process
         |
         v
      data/resumes
         |
         v
     ChromaDB
         |
         v
     Candidate Matching
         |
         v
  Ranking & Recommendations
```

---

# Project Structure

```text
AgenticProfileMatchingMCP/

├── app.py
├── ingest_resumes.py
├── matching_agent.py

├── filesystem_mcp_server.py
├── mcp_client.py
├── config.json

├── data/
│   ├── resumes/
│   │   ├── strong_match/
│   │   ├── medium_match/
│   │   ├── weak_match/
│   │   └── borderline/
│   │
│   └── jobs/
│       ├── jd_001_java_backend.txt
│       └── jd_002_react_lead.txt

├── graph/
│   ├── workflow.py
│   ├── state.py
│   └── nodes.py

├── tools/
│   ├── comparison_tool.py
│   ├── explanation_tool.py
│   ├── rag_search.py
│   ├── interview_questions.py
│   ├── rerank_tool.py
│   └── requirement_extractor.py

├── vector_db/
└── README.md
```

---

# MCP Server Implementation

## File

```text
filesystem_mcp_server.py
```

## Exposed MCP Resources

### list_resumes()

Returns all available resume files.

### read_resume(file_path)

Returns the content of a selected resume.

### list_jobs()

Returns all available job descriptions.

### read_job_description(file_path)

Returns job description content.

### batch_process()

Processes multiple resume files efficiently.

### watch_directory()

Monitors resume directories for newly added resumes.

### list_resources()

Provides MCP resource discovery.

---

# JSON-RPC 2.0 Implementation

## Request Example

```json
{
  "jsonrpc": "2.0",
  "method": "list_resumes",
  "params": {},
  "id": 1
}
```

## Response Example

```json
{
  "jsonrpc": "2.0",
  "result": [
    "resume1.txt",
    "resume2.txt"
  ],
  "id": 1
}
```

## Error Example

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32601,
    "message": "Method not found"
  },
  "id": 1
}
```

---

# MCP Client Integration

## File

```text
mcp_client.py
```

The MCP Client acts as the communication layer between the LangGraph agent and MCP Server.

Example:

```python
client.call(
    "list_resumes"
)
```

---

# Agent Refactoring

## Before MCP

```python
Path("data/resumes").rglob("*.txt")
file.read_text()
```

## After MCP

```python
client.call("list_resumes")

client.call(
    "read_resume",
    {
        "file_path": file
    }
)
```

Benefits:

* Cleaner architecture
* Separation of concerns
* Standardized interfaces
* Easier future integrations

---

# Configuration Management

## config.json

```json
{
  "resume_folder": "data/resumes",
  "job_folder": "data/jobs",
  "vector_db_folder": "vector_db"
}
```

All filesystem paths are managed centrally through configuration.

---

# Test Scenarios

## Test Case 1 - Resource Discovery

### Request

```python
client.call(
    "list_resources"
)
```

### Expected Result

Returns all available MCP resources.

---

## Test Case 2 - List Resumes

### Request

```python
client.call(
    "list_resumes"
)
```

### Expected Result

Returns available resume files.

---

## Test Case 3 - Read Resume

### Request

```python
client.call(
    "read_resume",
    {
        "file_path": path
    }
)
```

### Expected Result

Returns resume content.

---

## Test Case 4 - Batch Processing

### Request

```python
client.call(
    "batch_process"
)
```

### Expected Result

Processes all resumes successfully.

---

## Test Case 5 - Watch Directory

### Action

Add a new resume file into:

```text
data/resumes/strong_match/
```

### Expected Result

```text
New Resume Added
```

---

## Test Case 6 - End-to-End Agent Execution

### Command

```bash
python matching_agent.py
```

### Expected Result

* Candidate Retrieval
* Ranking
* Comparison Report
* Interview Questions
* Hiring Recommendations

---

# Running the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Create Vector Database

```bash
python ingest_resumes.py
```

## Run MCP Tests

```bash
python test_mcp.py
```

## Run Agent

```bash
python matching_agent.py
```

---

# Sample Output

```text
=== FINAL CANDIDATES ===

=== REPORTS ===

=== COMPARISON ===

=== INTERVIEW QUESTIONS ===

=== HIRING RECOMMENDATIONS ===
```

---

# Technologies Used

* Python
* LangGraph
* LangChain
* OpenAI
* ChromaDB
* MCP (Model Context Protocol)
* JSON-RPC 2.0
* Watchdog

---

# Future Enhancements

* Multi-MCP Integration
* Database MCP Server
* Web Search MCP Server
* Resume Upload UI
* Real-Time Resume Ingestion
* Agentic Hiring Workflow

---

# Conclusion

This project demonstrates the successful integration of MCP with a LangGraph-based Agentic Resume Matching System. The implementation replaces direct filesystem access with standardized MCP resources while preserving existing functionality and improving extensibility for future integrations.
