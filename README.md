# Business Intelligence & RAG AI Agent

A portfolio project demonstrating a tool-using GenAI assistant that combines:
- **LLM tool calling** to select tools based on user intent
- **RAG** over company knowledge documents
- **Embeddings and vector search** using Sentence Transformers + ChromaDB
- **SQL analytics** over structured sales and inventory data (SQLite)
- **Python and Pandas** for data preparation and analysis
- **Streamlit** interface for interactive testing

## Architecture

User question → LLM agent → tool selection:
1. `search_knowledge_base`: semantic retrieval from PDF/TXT documents
2. `query_business_data`: read-only SQL query over sales/inventory tables
→ LLM synthesizes a grounded answer.

## Run locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and add your OpenAI API key.
5. Run:
   ```bash
   streamlit run app.py
   ```

The first run downloads the embedding model. The app initializes a small sample SQLite database automatically.

## Example questions

- "What is the return policy for defective products?"
- "Which product has stock below its reorder level?"
- "Compare revenue by region."
- "What does the inventory policy say, and which products currently need replenishment?"
- "Summarize March sales by product."

## Add your own documents

Place `.txt` or text-based `.pdf` files in `sample_docs/`. For a clean re-index after changing documents, delete `data/chroma/` and restart the app.

## Safety and limitations

- SQL execution is restricted to read-only `SELECT` statements.
- The included company, policy and transaction data are fictional demo data.
- This is a learning/portfolio prototype, not a production system.
- Before production use, add authentication, authorization, robust SQL validation, observability, evaluation datasets, PII controls, tests and deployment hardening.

## Suggested next improvements

- Add a document ingestion page and metadata filters.
- Add RAG evaluation (answer relevance, context precision/recall).
- Add unit tests and prompt-injection defenses.
- Deploy behind authentication on Azure or Google Cloud.
- Add a Spark/PySpark batch-processing pipeline.
