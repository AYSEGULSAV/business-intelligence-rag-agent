# business-intelligence-rag-agent
# Business Intelligence & RAG AI Agent

An AI-powered business intelligence assistant that enables users to interact with company documents, sales data, and inventory information through natural language.

The project combines **Retrieval-Augmented Generation (RAG), semantic vector search, SQL querying, and LLM-based tool calling** to provide an intelligent interface for business information retrieval and analytics.

## Overview

Business Intelligence & RAG AI Agent is designed to simplify access to structured and unstructured business data.

Instead of manually searching documents or writing SQL queries, users can ask questions in natural language. The AI agent analyzes each question and selects the appropriate tool to retrieve relevant information.

The system supports two main capabilities:

- **Knowledge Retrieval:** Searches company policies, procedures, and documentation using semantic search.
- **Business Intelligence:** Retrieves and analyzes sales and inventory data through SQL queries.

Gemini function calling enables the agent to select and execute the appropriate tools based on the user's question.

## System Architecture

```text
                  User Question
                       |
                       v
                  Streamlit UI
                       |
                       v
                  Gemini AI Agent
                       |
                 Tool Selection
                       |
              +--------+--------+
              |                 |
              v                 v
       Knowledge Search     SQL Analytics
              |                 |
              v                 v
          Embeddings           SQLite
              |                 |
              v                 v
           ChromaDB       Sales & Inventory
              |                 |
              +--------+--------+
                       |
                       v
                Gemini Response
                       |
                       v
                  Final Answer
```

## Key Features

### 1. RAG-Based Document Retrieval

- Supports PDF and TXT documents.
- Extracts text from uploaded knowledge documents.
- Splits documents into overlapping text chunks.
- Generates embeddings using Sentence Transformers.
- Stores embeddings in a persistent ChromaDB collection.
- Performs semantic similarity search to retrieve relevant information.
- Includes source document metadata in retrieval results.

### 2. SQL-Based Business Intelligence

- Integrates with SQLite for structured business data.
- Supports natural-language questions about sales and inventory.
- Uses LLM-generated SQL queries to retrieve business information.
- Restricts database operations to read-only SELECT queries.
- Returns structured results for natural-language interpretation.

### 3. LLM-Based AI Agent

- Integrates Google Gemini 2.5 Flash.
- Uses function calling to select appropriate tools.
- Supports two specialized tools:
  - `search_knowledge_base`
  - `query_business_data`
- Executes iterative tool-calling workflows.
- Maintains an execution trace to inspect tool usage.

### 4. Interactive Chat Interface

- Built with Streamlit.
- Provides a conversational interface.
- Maintains chat history during the application session.
- Displays loading indicators during AI processing.
- Provides access to agent execution traces.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Google Gemini 2.5 Flash | LLM and AI agent |
| Google GenAI SDK | Gemini API integration |
| Streamlit | User interface |
| ChromaDB | Persistent vector storage |
| Sentence Transformers | Embedding generation |
| SQLite | Business data storage |
| Pandas | Data processing |
| PyPDF | PDF text extraction |

## Project Structure

```text
business_intelligence_rag_agent/
│
├── app.py                 # Streamlit application
├── agent.py               # Gemini AI agent and tool calling
├── database.py            # SQLite database operations
├── knowledge.py           # RAG and semantic search
├── tools.py               # Agent tool integrations
│
├── sample_docs/           # Sample PDF and TXT documents
│
├── data/
│   ├── business.db        # SQLite database (generated)
│   └── chroma/            # Persistent vector database (generated)
│
├── .env                   # Environment variables (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Google Gemini API key

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd business_intelligence_rag_agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## Example Use Cases

**Sales Analytics**
- Which products have the highest sales?
- How many units were sold in each region?
- What are the monthly sales trends?

**Inventory Management**
- Which products are below their reorder levels?
- How much stock is available for each product?
- Which warehouse requires inventory replenishment?

**Company Knowledge**
- What does the company documentation say about return policies?
- What procedures are described in the company documents?
- What information is available about inventory management?

## Learning Outcomes

This project provided practical experience with:

- Large Language Model integration.
- AI agents and function calling.
- Retrieval-Augmented Generation (RAG).
- Semantic search and embedding generation.
- Vector database integration.
- Natural language to SQL workflows.
- Structured and unstructured data integration.
- Python-based AI application development.

## Project Status

**Status: Prototype**

The project demonstrates the integration of RAG, SQL analytics, and LLM-based tool calling in a unified business intelligence application.

Potential future improvements include larger business datasets, advanced SQL validation, retrieval evaluation, analytics visualizations, and expanded agent capabilities.
