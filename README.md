# App Compiler

Compiler-style software generation system.

Pipeline:

Natural Language
↓

Intent Extraction
↓

System Design
↓

Schema Generation
↓

Validation

↓

Repair

↓

Runtime

Tech Stack:
- FastAPI
- Python
- JSON

Features:
- Deterministic pipeline
- Validation engine
- Repair engine
- Runtime generation
- Evaluation framework

Run:

```bash
uvicorn main:app --reload
```