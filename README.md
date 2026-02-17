# Dream Journal

A proof-of-concept Flask app combining **PostgreSQL** and **Gemma 3 270M** (via Ollama). Log your dreams and get AI-generated interpretations.

## Prerequisites

- Python 3.10+
- PostgreSQL — see [POSTGRESQL_TUTORIAL.md](POSTGRESQL_TUTORIAL.md) for install and usage
- [Ollama](https://ollama.com) with Gemma 3 270M

## Setup

### 1. Create the database

```bash
createdb dream_journal
```

### 2. Install Ollama and pull the model

```bash
# Install Ollama from https://ollama.com
ollama pull gemma3:270m
ollama serve   # if not already running
```

### 3. Install Python dependencies

```bash
cd AI_DBS
pip install -r requirements.txt
```

### 4. Configure (optional)

Copy `.env.example` to `.env` and adjust if needed. Defaults work for local development.

### 5. Run

```bash
python app.py
```

Open http://localhost:5000

## Project Structure

```
AI_DBS/
├── app.py              # Flask app, DB, Ollama integration
├── templates/          # HTML templates
├── requirements.txt
├── .env.example
└── README.md
```

## Flow

1. **Add dream** → Saves to PostgreSQL
2. **Interpret** → Calls Gemma 3 via Ollama, stores result in DB
3. **View** → Lists all dreams with interpretations
