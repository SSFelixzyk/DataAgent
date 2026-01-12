# Alibaba DataAgent (Python Version)

## 📖 Project Overview
This project is a Python-based rewrite and improvement of the original [Alibaba DataAgent](https://github.com/alibaba/spring-ai-alibaba). It transitions the architecture from **Spring + Spring AI** to **Python + LangGraph**, offering a more flexible and modern approach to building agentic data applications.

The goal is to provide a robust framework for Text-to-SQL and data analysis tasks, leveraging the power of Large Language Models (LLMs) and graph-based orchestration.

## ✨ Key Features
- **Modern Stack**: Built with **FastAPI** for the backend and **Streamlit** for the frontend.
- **Agent Orchestration**: Uses **LangGraph** for stateful, multi-step agent workflows.
- **LLM Integration**: Powered by **LangChain**, supporting various LLM providers (DashScope, OpenAI, DeepSeek).
- **Database Support**: Async SQLAlchemy support for MySQL and SQLite.
- **Vector Search**: Integrated with **Milvus** for schema recall and RAG capabilities.

## 📂 Project Structure
The project follows a modular architecture:
- `app/api`: FastAPI routes and endpoints.
- `app/core`: Configuration and database setup.
- `app/graph`: LangGraph workflow definitions (nodes, state, edges).
- `app/services`: Business logic for LLMs, schema retrieval, etc.
- `streamlit_app.py`: Interactive frontend for testing and visualization.

## 🛠️ Prerequisites
- **Python**: 3.10+
- **Database**: MySQL or SQLite
- **Vector Store**: Milvus (optional, for advanced schema recall)

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd DataAgent
```

### 2. Environment Setup
It is recommended to use a virtual environment.

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
Create a `.env` file in the root directory. You can use `.env.example` as a template.

```ini
# .env
DATABASE_URL=sqlite+aiosqlite:///./test.db
DASHSCOPE_API_KEY=sk-xxx
# Add other keys as needed (OPENAI_API_KEY, DEEPSEEK_API_KEY)
```

### 5. Run the Application

#### Backend (FastAPI)
Start the API server:
```bash
python main.py
```
The API will be available at `http://localhost:8000`. API docs at `http://localhost:8000/docs`.

#### Frontend (Streamlit)
Start the interactive UI:
```bash
streamlit run streamlit_app.py
```

## 🔮 Future Plans
- [ ] Comprehensive evaluation of Text-to-SQL accuracy.
- [ ] Performance benchmarking against the original Java implementation.
- [ ] Enhanced schema recall using advanced RAG techniques.
- [ ] Support for more database dialects.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.
