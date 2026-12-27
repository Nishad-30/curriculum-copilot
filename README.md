# Curriculum Copilot

An on-device question answering assistant for the AICTE Model Curriculum for B.Tech in AI and Data Science (2021, 157 pages). The model runs on your own machine through Ollama, with no paid API or cloud model.

## Features

- Shows the PDF page and passage it retrieved, or the semester table it used
- Answers credit totals and comparisons from SQLite, so code does the arithmetic
- Says "Not found in this document" when the answer is missing
- Runs on a CPU-only laptop with 8 GB RAM

## How it works

```
Question
   |
   +-- credit total or comparison --> SQLite lookup (sql_route.py)
   |
   +-- everything else -----------> embed, retrieve 4 chunks, Granite 4.2 3B (rag.py)
```

| Part | Choice |
|---|---|
| Language model | `ibm/granite4.2:3b` (3.66B parameters, Apache 2.0) |
| Embeddings | `nomic-embed-text` |
| Search | Cosine similarity with NumPy |
| Structured data | SQLite |
| Interface | Streamlit |

## Setup (Windows)

You need [Python 3.11](https://www.python.org/) or newer, [Ollama](https://ollama.com/) and a few GB of free disk space. Model downloads take longer on a slow connection.

```powershell
git clone https://github.com/Nishad-30/curriculum-copilot.git
cd curriculum-copilot
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

ollama pull ibm/granite4.2:3b
ollama pull nomic-embed-text

python build_db.py
python rag.py index
```

The curriculum must be in the project folder as `curriculum.pdf` ([source](https://aicte.gov.in/sites/default/files/CS%20(AIDS).pdf)).

## Usage

```powershell
streamlit run app.py
```

Then open `http://localhost:8501`. Example questions:

- What are the total credits in the first year?
- Which semester has the most credits?
- Name one textbook listed for Machine Learning.

## Results

Measured on a RedmiBook 15 Pro (Intel i5-11300H, 8 GB RAM, CPU only), with 25 questions.

| Measure | Plain RAG | SQL + RAG |
|---|---|---|
| Accuracy | 17/25 | 22/25 |
| Made something up | 1/25 | 0/25 |
| Average response time | 38.8 s | 34.1 s |
| Median response time | 36.3 s | 37.4 s |

The loaded models used about 3.1 GB (`ollama ps`). The SQL route was designed after seeing the plain RAG failures, so 88% is likely to overstate accuracy on new questions.

To reproduce:

```powershell
python evaluate.py results_baseline.csv
python evaluate.py results_after.csv --sql
```

Mark the `correct (1/0)` and `made_up (1/0)` columns by hand, then:

```powershell
python summarize.py results_baseline.csv results_after.csv
```

## Files

| File | Purpose |
|---|---|
| `app.py` | Web interface |
| `assistant.py` | Tries SQL first, then RAG |
| `rag.py` | Indexing and retrieval |
| `sql_route.py` | Credit totals and comparisons |
| `courses.csv`, `build_db.py` | Course table and database builder |
| `questions.csv` | The 25 test questions |
| `evaluate.py`, `summarize.py`, `memory.py` | Measurement scripts |

## Known limitations

- The document contradicts itself in places (for example, Project II is 7 credits in one table and 7.5 in its course description). The assistant does not flag this yet.
- Answers from RAG take about 40 seconds on CPU.
- There is no separate scope check or adversarial test yet. Refusal relies on a similarity threshold and the prompt.
- The SQL route covers only credit totals and comparisons.

## AI tools used

Claude was used to plan the approach, draft the code, transcribe the course table, grade the answers and write documentation. Ollama runs the local models.
