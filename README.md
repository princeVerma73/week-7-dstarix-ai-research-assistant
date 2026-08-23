# AI Research Assistant

An AI Research Assistant built with **LangGraph** that searches the web for relevant information, processes retrieved results, and generates a concise research summary with source attribution.

The project demonstrates agent-based workflows, tool calling, query rewriting, conditional routing, state management, and basic agent memory.

---

## Features

- Web research using Tavily
- Gemini-powered AI agent
- Query rewriting for better search queries
- Custom research tool
- Conditional tool routing with LangGraph
- Structured research result processing
- AI-generated research summaries
- Source attribution with URLs
- Basic conversation memory using LangGraph checkpointing
- Error handling for research and LLM failures
- Local evaluation tests for research processing

---

## Architecture

```text
                         User Question
                              |
                              v
                      Query Rewriter
                              |
                              v
                         Agent Node
                              |
                              v
                     Need Research?
                       /          \
                     YES           NO
                      |             |
                      v             |
                Research Tool       |
                      |             |
                      v             |
                 Tavily Search      |
                      |             |
                      v             |
              Structured Results    |
                      |             |
                      v             |
                Process Results     |
                      |             |
                      +------^------+
                             |
                             v
                       Summarization
                             |
                             v
                   Final Answer + Sources
```

---

## Conversation Memory

The assistant uses LangGraph checkpointing to maintain conversation context during a session.

Example:

```text
User:
What is Retrieval Augmented Generation?

AI:
[Research-based explanation]

User:
What are its main benefits?

AI:
[Understands that "its" refers to RAG]
```

The current implementation uses `InMemorySaver`, so conversation memory is available while the application is running.

---

## Tech Stack

- Python
- LangGraph
- LangChain
- Google Gemini
- Tavily Search
- python-dotenv

---

## Project Structure

```text
week-7-dstarix-ai-research-assistant/
|
+-- app/
|   +-- __init__.py
|   +-- graph.py
|   +-- state.py
|   +-- nodes.py
|
+-- tools/
|   +-- __init__.py
|   +-- research_tools.py
|
+-- llm/
|   +-- __init__.py
|   +-- model.py
|
+-- services/
|   +-- __init__.py
|
+-- evaluation/
|   +-- __init__.py
|   +-- test_cases.py
|   +-- run_evaluation.py
|
+-- screenshots/
|
+-- .env
+-- .env.example
+-- .gitignore
+-- config.py
+-- main.py
+-- requirements.txt
+-- README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd week-7-dstarix-ai-research-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never commit the `.env` file to GitHub.

---

## Run the Application

```bash
python main.py
```

Example:

```text
============================================================
AI RESEARCH ASSISTANT
============================================================
Type 'exit' to end the conversation.

You: What is Retrieval Augmented Generation?

AI Research Assistant:
Retrieval Augmented Generation (RAG) is ...

Sources:
1. ...
2. ...
3. ...
```

The application supports follow-up questions within the same session.

---

## Evaluation

The project includes local evaluation tests for research-result processing.

Run:

```bash
python -m evaluation.run_evaluation
```

Current result:

```text
PASS: Basic research result processing
PASS: Multiple source processing
PASS: Empty research handling

Result: 3/3 tests passed
```

These evaluation tests use mock research data and do not require live API calls.

---

## Key LangGraph Concepts Demonstrated

### Nodes

The workflow contains separate nodes for:

- Query rewriting
- Agent reasoning
- Research processing
- Summarization

### Conditional Routing

The agent determines whether a research tool is required.

```text
Agent
  |
  +-- Tool required --> Research Tool
  |
  +-- No tool --------> Summarization
```

### State

The graph state maintains:

- Messages
- Search query
- Research results
- Processed information
- Final summary

### Agent Memory

LangGraph checkpointing maintains conversation state during a session.

---

## Future Improvements

Possible future improvements include:

- Persistent database-backed memory
- Multiple research tools
- Advanced retrieval strategies
- Metadata filtering
- Multi-document research
- Improved source ranking
- More comprehensive evaluation

---

## Internship Task

This project was developed as part of the **DStarix Generative AI Internship — Week 7**.

---

## Author

**Prince Verma**
