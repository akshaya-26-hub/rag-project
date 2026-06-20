# Enterprise RAG Research Assistant

## Overview
Enterprise RAG Research Assistant is a Retrieval-Augmented Generation (RAG) application that retrieves relevant information from a large collection of PDF documents and generates accurate answers based on retrieved context.

## Features
- Retrieval-Augmented Generation (RAG)
- FAISS Vector Database
- FlashRank Reranking
- Prompt Engineering
- Input Guardrails
- Output Guardrails
- Fallback Mechanism
- Streamlit Interface

## Technology Stack
- Python
- Streamlit
- LangChain
- FAISS
- HuggingFace Embeddings
- FlashRank
- Transformers

## Workflow
1. User enters a query.
2. Query embedding is generated.
3. FAISS retrieves relevant chunks.
4. FlashRank reranks retrieved chunks.
5. Top chunks are sent to the LLM.
6. Answer is generated.
7. If LLM fails, raw retrieved chunks are displayed.

## Retrieval Strategy
- Semantic Search using FAISS
- Retrieve Top 10 Chunks
- Rerank using FlashRank
- Return Top Relevant Chunks

## Security
- Prompt Injection Detection
- Input Validation
- Output Verification

## Fallback Mechanism
If AI generation fails, retrieved document chunks are displayed directly to the user.

## Author
Akshaya N G