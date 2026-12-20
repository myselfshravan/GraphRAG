"""Runtime configuration, read from the environment (or a local .env file).

Setup:  cp config.example.py config.py  &&  cp .env.example .env  (then fill in .env).
config.py and .env are gitignored. Never commit real keys.
"""

import os

from dotenv import load_dotenv

load_dotenv()

# Weaviate Cloud (vector search over articles and MeSH terms)
WCD_URL = os.getenv("WCD_URL", "")
WCD_API_KEY = os.getenv("WCD_API_KEY", "")

# OpenAI (Weaviate text2vec vectoriser + final summarisation)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Databricks (optional: only needed to download the RDF graph from a workspace)
DATABRICKS_SERVER_HOSTNAME = os.getenv("DATABRICKS_SERVER_HOSTNAME", "")
DATABRICKS_ACCESS_TOKEN = os.getenv("DATABRICKS_ACCESS_TOKEN", "")
DATABRICKS_HTTP_PATH = os.getenv("DATABRICKS_HTTP_PATH", "")

# PubMed knowledge graph (Turtle). If RDF_LOCAL_PATH exists, no download happens.
RDF_LOCAL_PATH = os.getenv("RDF_LOCAL_PATH", "data/PubMedGraph.ttl")
RDF_WORKSPACE_PATH = os.getenv("RDF_WORKSPACE_PATH", "/Workspace/PubMedGraph.ttl")
