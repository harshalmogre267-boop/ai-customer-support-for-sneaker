# AI Sneaker Support Agent

A Streamlit customer support chatbot for sneaker stores. It uses guardrails, product retrieval, session memory, and optional Gemini response generation.

## Features

- Sneaker-only input guardrails for politics, finance, medical, and coding topics
- Product retrieval across a local sneaker catalog
- Product recommendations, comparisons, pricing, sizes, colors, and product links
- Streamlit chat interface with session history
- Optional Gemini 2.5 Flash integration through `GEMINI_API_KEY`
- Local fallback responses when no API key is configured

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Gemini Setup

Create a `.env` file or set an environment variable:

```powershell
$env:GEMINI_API_KEY="your-api-key"
```

The app works without Gemini by using deterministic responses from retrieved product data.

## Project Structure

```text
app.py
requirements.txt
src/
  agent.py
  catalog.py
  guardrails.py
  retrieval.py
  schema.py
data/
  products.json
tests/
  test_agent.py
  test_guardrails.py
  test_retrieval.py
```

## Notes

The current product knowledge base is a local seed catalog. To make it real-time, replace or periodically refresh `data/products.json` from approved brand catalog feeds, then regenerate vector indexes if you add ChromaDB or FAISS.
