# Mini Semantic Search Engine

A from-scratch implementation of semantic search using cosine similarity, 
built to understand the core math behind vector search systems (the same 
principle used in RAG/embedding-based retrieval).

## How it works
1. Builds a vocabulary from all documents
2. Converts each document and query into a word-frequency vector
3. Computes cosine similarity between query vector and document vectors
4. Ranks documents by similarity score

## Tech
- Python, NumPy only — no external embedding/ML libraries

## Example
\`\`\`
Query: 'AI and neural networks'
Score: 0.XX | Neural networks are inspired by the human brain
Score: 0.XX | Deep learning is a subset of machine learning...
\`\`\`

## Why I built this
Wanted to understand the math behind embeddings and semantic search 
before using libraries like sentence-transformers — this strips it 
down to the core idea: similarity = direction, not exact word match.
