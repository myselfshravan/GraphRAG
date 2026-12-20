# GraphRAG for Medicine

**Vector search finds the papers. A MeSH knowledge graph makes them precise. An LLM explains them in plain English.**

[![CI](https://github.com/myselfshravan/GraphRAG/actions/workflows/ci.yml/badge.svg)](https://github.com/myselfshravan/GraphRAG/actions/workflows/ci.yml)
![Python 3.12](https://img.shields.io/badge/python-3.12-blue) ![Streamlit](https://img.shields.io/badge/UI-Streamlit-ff4b4b) ![Weaviate](https://img.shields.io/badge/vectors-Weaviate-00c29a) ![RDF](https://img.shields.io/badge/graph-RDF%20%2B%20SPARQL-1f6feb)

A Graph RAG app over **PubMed** abstracts. Plain vector RAG retrieves text that *sounds* relevant.
This app adds a knowledge graph: every article is tagged with **MeSH** (Medical Subject Headings,
the NLM's controlled vocabulary). You can widen or narrow a query through the official MeSH
hierarchy, filter articles with SPARQL by the exact concepts you picked, and only then send the
survivors to an LLM for a summary a non-doctor can read.

## Why it's cool

- **Hybrid retrieval, not just embeddings.** Semantic recall comes from Weaviate `near_text`. Precision comes
  from a SPARQL filter over an RDF graph of articles ↔ MeSH terms.
- **Live medical ontology.** Synonyms and narrower concepts are pulled from the NLM's public MeSH
  SPARQL endpoint (`id.nlm.nih.gov/mesh/sparql`), so "Mouth Neoplasms" can expand to "Gingival Neoplasms",
  "Tongue Neoplasms" and more, two levels deep.
- **Human-in-the-loop term refinement.** Expand the MeSH tree interactively, tick the concepts you
  want, and articles get ranked by how many selected concepts they carry.
- **Grounded summaries.** The LLM only sees the abstracts that passed the graph filter, and you write
  the instruction.
- **Plus a Microsoft GraphRAG index** (`graphrag_index/`) built over a Project Gutenberg text, with tuned
  entity, claim and community-report prompts.

## How it works

```mermaid
flowchart LR
  Q[Search query] --> W[(Weaviate<br/>Article + term collections<br/>OpenAI vectors)]
  W -->|top-k articles + URIs| T1[Tab 1: Search Articles]
  M[MeSH term] --> W
  W -->|similar MeSH terms| T2[Tab 2: Refine Terms]
  T2 <-->|synonyms + narrower concepts| N[(NLM MeSH<br/>SPARQL endpoint)]
  T1 & T2 --> T3[Tab 3: Filter & Summarize]
  G[(PubMedGraph.ttl<br/>RDF: Article ↔ MeSHTerm)] -->|SPARQL filter + rank| T3
  T3 -->|selected abstracts| L[OpenAI gpt-4o-mini]
  L --> S[Plain-English summary]
```

1. **Search Articles**: vector search on the Weaviate `Article` collection. The result URIs are kept for step 3.
2. **Refine Terms**: vector search on the MeSH `term` collection, then expand each hit through the live
   MeSH hierarchy (alt names + narrower descriptors) and tick the concepts you want.
3. **Filter & Summarize**: SPARQL over the local RDF graph keeps only the step-1 articles tagged
   with your concepts and ranks them by overlap. Then you summarise them with the LLM.

## Quickstart

```sh
git clone https://github.com/myselfshravan/GraphRAG.git && cd GraphRAG
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp config.example.py config.py && cp .env.example .env   # then fill in .env
streamlit run app.py
```

What you need:

| Piece | Used for | Notes |
|---|---|---|
| Weaviate Cloud cluster (`WCD_URL`, `WCD_API_KEY`) | Tabs 1–2 | Load the `Article` and `term` collections with `vector_kg.ipynb` from a PubMed + MeSH CSV at `data/PubMed_Dataset.csv`. |
| `OPENAI_API_KEY` | Vectoriser + summary | Sent to Weaviate as the `X-OpenAI-Api-key` header, and used for `gpt-4o-mini`. |
| `data/PubMedGraph.ttl` | Tab 3 | The RDF graph. `vector_kg.ipynb` builds it from the same CSV and writes it to `RDF_LOCAL_PATH`, or set the `DATABRICKS_*` and `RDF_WORKSPACE_PATH` variables to download it from a Databricks workspace on first use. |

The UI boots without any credentials (CI checks this), and each tab reports a clear error until its backend is configured.

### Tests

```sh
pip install pytest
python -m pytest -q
```

Covers MeSH URI normalisation, term sanitising, SPARQL literal escaping, graph ranking against
an in-memory Turtle fixture, and a headless Streamlit `AppTest` render of all three tabs.

## Repo map

```
app.py                     Streamlit app (3 tabs)
config.example.py          env-driven config → copy to config.py
query_function/
  weaviate_queries.py      Weaviate Cloud client + near_text queries
  rdf_query.py             RDF/SPARQL filtering, MeSH SPARQL expansion, Databricks download
  databricks_queries.py    Databricks SQL helper
vector_kg.ipynb            build the Weaviate collections + the RDF graph from the PubMed CSV
load_data.ipynb            Microsoft GraphRAG index experiments (graphrag_index/)
wsn.py, wsn_project.py     bonus: Tkinter wireless-sensor-network routing visualisers (BFS, energy-aware)
```

## Tech stack

Python · Streamlit · Weaviate (v4 client, Weaviate Cloud) · OpenAI · RDFLib + SPARQLWrapper ·
NLM MeSH SPARQL · Databricks · Microsoft GraphRAG · pytest · GitHub Actions.
