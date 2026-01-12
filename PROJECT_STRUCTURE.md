# Python DataAgent Project Structure

This document outlines the directory structure for the Python version of the DataAgent backend.

## Root Directory: `DataAgent/`

```text
DataAgent/
├── app/                     # Main Application Logic
│   ├── api/                 # API Layer (FastAPI)
│   │   ├── routes/          # Route definitions
│   │   │   ├── chat.py      # Chat endpoints
│   │   │   └── agent.py     # Agent management endpoints
│   │   └── deps.py          # Dependency injection
│   │
│   ├── core/                # Core Configuration
│   │   ├── config.py        # Environment variables & settings
│   │   └── database.py      # Database connection setup
│   │
│   ├── graph/               # LangGraph Workflow
│   │   ├── nodes/           # Node Implementations
│   │   │   ├── query_rewrite.py
│   │   │   ├── schema_recall.py
│   │   │   ├── sql_generate.py
│   │   │   ├── sql_execute.py
│   │   │   └── ...
│   │   ├── state.py         # Graph State Definition
│   │   └── workflow.py      # Graph Construction & Compilation
│   │
│   ├── models/              # Data Models
│   │   ├── domain/          # Internal domain entities
│   │   └── schemas/         # Pydantic schemas for API
│   │
│   ├── services/            # Business Services
│   │   ├── llm_service.py   # LLM interaction wrapper
│   │   ├── schema_service.py# RAG & Schema retrieval
│   │   └── vector_store.py  # Vector DB client
│   │
│   └── prompts/             # Prompt Templates
│       ├── mix_sql_generator.txt
│       └── ...
│
├── tests/                   # Test Suite
│   ├── unit/
│   └── integration/
│
├── main.py                  # Application Entry Point
├── pyproject.toml           # Project Dependencies
└── .env.example             # Environment Variables Template
```

## Key Technology Stack
- **Web Framework**: FastAPI
- **Agent Framework**: LangGraph
- **LLM Orchestration**: LangChain
- **Database**: SQLAlchemy (Async)
- **Vector Store**: Milvus / FAISS
