# LangGraph AI Agent

A conversational AI agent built with LangGraph, FastAPI, and PostgreSQL. Features persistent memory, math tools, and both REST API and web UI interfaces.

## 🚀 Features

- **Conversational AI**: Powered by LangGraph and OpenAI GPT-4
- **Math Tools**: Built-in calculator functions (add, multiply, divide)
- **Persistent Memory**: PostgreSQL-based conversation checkpoints
- **Streaming Responses**: Real-time chat streaming
- **Dual Interfaces**: REST API + Chainlit web UI
- **Monitoring**: Langfuse integration for observability
- **Containerized**: Full Docker setup with health checks

## 🛠️ Tech Stack

- **Backend**: FastAPI, LangGraph, LangChain
- **Database**: PostgreSQL with async connections
- **AI**: OpenAI GPT-4, Langfuse monitoring
- **UI**: Chainlit web interface
- **Deployment**: Docker & Docker Compose

## 📋 Prerequisites

- Python 3.12+
- Docker & Docker Compose
- OpenAI API key
- Langfuse account (optional)

## 🏃‍♂️ Quick Start

### Local Development

1. **Clone & Setup**
   ```bash
   git clone <repo-url>
   cd langgraph-project
   cp .env.example .env
   # Edit .env with your OpenAI API key
   ```

2. **Install Dependencies**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install poetry
   poetry install
   ```

3. **Run Locally**
   ```bash
   # Start PostgreSQL (via Docker)
   docker run -d -p 5432:5432 -e POSTGRES_DB=langgraph postgres

   # Start the app
   fastapi dev src/main.py
   ```

4. **Access**
   - API Docs: http://localhost:8000/docs
   - Web UI: http://localhost:8000/assistant

### Docker Deployment

1. **Build & Run**
   ```bash
   docker compose up --build
   ```

2. **Access**
   - API: http://localhost:8000
   - Web UI: http://localhost:8000/assistant

## 📡 API Endpoints

### Chat API
- `GET /chat/response/{message}` - Get AI response
- `GET /chat/stream/{message}` - Stream AI response

### Health Check
- `GET /` - Service health status

## 🔧 Configuration

Key environment variables in `.env`:

```env
OPENAI_API_KEY=your_openai_key
LANGFUSE_SECRET_KEY=your_langfuse_key  # Optional
LANGFUSE_PUBLIC_KEY=your_langfuse_key  # Optional
DB_HOST=db  # 'localhost' for local, 'db' for Docker
```

## 🏗️ Project Structure

```
src/
├── agent/           # LangGraph agent logic
│   ├── langgraph_agent.py
│   └── tools/       # Agent tools (math functions)
├── apis/            # FastAPI routes
│   ├── chat.py      # Chat endpoints
│   └── health.py    # Health checks
├── assistant_ui/    # Chainlit web interface
├── utils/           # Utilities (logging, config)
└── main.py          # FastAPI app entry point
```

## 📄 License

MIT License - see LICENSE file for details