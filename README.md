# Project: RAG with Knowledge Graph

This repository provides a modular Python package for building a Retrieval-Augmented Generation (RAG) system enhanced with a knowledge graph. The codebase is designed for maintainability, reproducibility, and production-readiness, supporting hybrid retrieval and graph-based reasoning.

## Features
- Modular architecture for easy extension and testing
- Wikipedia data ingestion and text chunking
- Knowledge graph construction and persistence with Neo4j
- Vector store creation and retrieval (FAISS + OpenAI embeddings)
- Entity extraction and Cypher query utilities
- Orchestrated RAG chain for conversational and hybrid retrieval

## Structure
- `src/rag_graph/`: Core modules (config, ingest, graph, retrieval, entity extraction, RAG chain)
- `scripts/`: Pipeline and entry-point scripts
- `requirements.txt`: Python dependencies
- `.gitignore`: Version control hygiene

## Usage
1. Clone the repository and create a virtual environment
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Set environment variables (e.g., `OPENAI_API_KEY`, `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`) in a `.env` file or your shell
4. Run the pipeline:
   ```sh
   python -m scripts.run_pipeline
   ```

## Notes
- See `NOTES.md` for development notes and next steps
- Example Wikipedia titles and pipeline configuration can be customized in `scripts/run_pipeline.py`

## License
MIT License
