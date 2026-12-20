# Launch post drafts

## X / Twitter

Vector RAG gives you text that *sounds* right. In medicine, that's not good enough.

So I built **GraphRAG for Medicine**:

- Weaviate vector search over PubMed
- the NLM's MeSH ontology, queried live over SPARQL
- an RDF knowledge graph that filters articles to the exact concepts you pick
- an LLM summary a non-doctor can read

Embeddings for recall, a knowledge graph for precision.

github.com/myselfshravan/GraphRAG

## LinkedIn

**Embeddings find papers that sound relevant. A knowledge graph finds the ones that actually are.**

I built **GraphRAG for Medicine**, a retrieval app over PubMed abstracts that combines vector search with the National Library of Medicine's MeSH ontology:

1. **Search**: semantic search in Weaviate pulls candidate articles.
2. **Refine**: your query expands through the live MeSH hierarchy (synonyms, narrower concepts, two levels deep) over NLM's public SPARQL endpoint. You pick exactly the concepts you mean.
3. **Filter & summarise**: a SPARQL query over an RDF graph of articles ↔ MeSH terms keeps only the articles tagged with those concepts and ranks them by overlap. Then an LLM turns the survivors into a plain-English brief.

The result is RAG with a controlled vocabulary behind it: precise, explainable, and grounded in the medical literature's own taxonomy.

Stack: Streamlit, Weaviate, OpenAI, RDFLib/SPARQL, Databricks, plus a Microsoft GraphRAG index on the side. Tested in CI, including a headless render of the full UI.

github.com/myselfshravan/GraphRAG
