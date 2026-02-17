# Mitigating Contextual Sycophancy in RAG Pipelines

This repository contains simulation code for detecting and mitigating contextual sycophancy in Retrieval‑Augmented Generation (RAG) systems.

## Features
- Baseline RAG pipeline (OpenAI)
- Hostile retrieval simulation
- Context validation layer
- Conflict detection
- Evaluation metrics

## Setup

```bash
pip install -r requirements.txt
```

Add your OpenAI API key:

```bash
export OPENAI_API_KEY=your_key_here
```

## Run Simulation

```bash
python simulation/hostile_retrieval.py
```
