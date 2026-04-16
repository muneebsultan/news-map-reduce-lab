# news-map-reduce-lab

A small **research-oriented** codebase for working with multi-article news text: **map–reduce style summarization** (via LangChain) and a **VADER + NLTK** preprocessing pipeline for sentiment scoring. Prompts live in dedicated modules so you can version and compare runs like experiments, not one-off notebook cells.

---

## What you get

| Capability | Implementation |
|------------|------------------|
| **Multi-document summarization** | LangChain `load_qa_chain` with `chain_type="map_reduce"`, default sector-structured analyst prompt |
| **Configurable prompts** | `src/news_research/summarization/prompts.py` — edit or swap prompts without touching chain logic |
| **Sentiment** | `NewsSentimentAnalyzer`: clean → POS → lemmatize → VADER compound → label |
| **Legacy entry points** | Root `map_reduce.py` and `sentiments/sentiment_analysis.py` wire `src` onto the path for older notebooks |

---

## Requirements

- **Python 3.10+**
- **OpenAI API key** for summarization (read from the environment; never hard-code keys)
- Dependencies listed in `pyproject.toml` / `requirements.txt` (LangChain stack, `pandas`, `nltk`, `vaderSentiment`, `python-dotenv`, etc.)

---

## Quick start

```bash
git clone <your-repo-url>
cd news-map-reduce-lab   # or your current folder name

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -e .
# or: pip install -r requirements.txt
```

**Environment**

```bash
copy .env.example .env        # Windows
# cp .env.example .env        # Unix

# Edit .env and set:
# OPENAI_API_KEY=sk-...
```

Optional: NLTK data may download automatically on first use; ensure you have network access once.

---

## Usage

### Summarization (recommended API)

```python
from news_research import summarize_texts

chunks = [
    "Headline A: … body …",
    "Headline B: … body …",
]
report = summarize_texts(chunks)
print(report)
```

Custom analyst instruction (same chain, different “question”):

```python
from news_research import summarize_texts

out = summarize_texts(chunks, query="Summarize only finance-related items in bullet form.")
```

### Sentiment

```python
from news_research import NewsSentimentAnalyzer

analyzer = NewsSentimentAnalyzer()
df = analyzer.load_text(title="Example", text="Markets rose on strong earnings.")
df = analyzer.process_news(df)
print(df[["Sentiment Score", "Analysis text"]])
```

Load from CSV (expects columns `title`, `text`, `sentiment`, `sentimentscore`):

```python
df = analyzer.load_csv("path/to/sentiments.csv", load=100)
df = analyzer.process_news(df)
```

### Legacy shims

```python
# Same repo root; loads .env if python-dotenv is installed
from map_reduce import summarize, summarize_texts

from sentiments.sentiment_analysis import sentiment_Analysis_news  # alias → NewsSentimentAnalyzer
```

---

## Project layout

```
news-map-reduce-lab/
├── README.md
├── pyproject.toml
├── requirements.txt
├── .env.example
├── .gitignore
├── map_reduce.py                 # path bootstrap + re-exports
├── Summarization.ipynb           # PDF / Ollama / OpenAI experiments
├── make_summary.ipynb            # broader pipeline experiments
├── sentiments/
│   └── sentiment_analysis.py     # compatibility wrapper
└── src/
    └── news_research/
        ├── __init__.py
        ├── summarization/
        │   ├── prompts.py        # default sector prompt
        │   └── map_reduce_chain.py
        └── sentiment/
            └── news_sentiment.py
```

---

## Reproducibility notes

- **Prompts** are centralized in `prompts.py`; cite or hash that file when you write up results.
- **Models and temperature** are set in `map_reduce_chain.py` (e.g. `OpenAI(temperature=0)`); change there for controlled A/B runs.
- **Notebooks** (`Summarization.ipynb`, `make_summary.ipynb`) are for exploration; for publication-quality runs, prefer calling the package from small scripts and logging configs (YAML/JSON) alongside outputs.

---

## Security

- Use **environment variables** or a local `.env` file for `OPENAI_API_KEY`.
- **Never commit** `.env` or real keys (`.gitignore` already ignores `.env`).
- If a key was ever committed or shared, **rotate it** in the OpenAI dashboard.

---

## Name on PyPI vs import

The **distribution** name in `pyproject.toml` is `news-map-reduce-lab`; the **Python package** you import is still `news_research` (folder under `src/`). Install with `pip install -e .` from the repo root, then `import news_research`.

---

## License

Add a `LICENSE` file for your use case (e.g. MIT, Apache-2.0, or “research only”). This template does not ship a license by default.

