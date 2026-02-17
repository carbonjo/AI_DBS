"""
Dream Journal - A Flask + PostgreSQL + Gemma 3 proof of concept.

Log your dreams, get AI-generated interpretations.
"""
import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass
from flask import Flask, render_template, request, redirect, url_for
import psycopg2
from psycopg2.extras import RealDictCursor
import requests

app = Flask(__name__)

# Config
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/dream_journal")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL = "gemma3:270m"


def get_db():
    """Get a database connection."""
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)


def init_db():
    """Create the dreams table if it doesn't exist."""
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS dreams (
                    id SERIAL PRIMARY KEY,
                    content TEXT NOT NULL,
                    interpretation TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()


def get_interpretation(dream_text: str) -> str:
    """Call Gemma 3 270M via Ollama to interpret a dream."""
    prompt = f"""In 2-3 short sentences, give a brief, friendly interpretation of this dream. Be creative but concise.

Dream: {dream_text}

Interpretation:"""
    try:
        r = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={"model": MODEL, "prompt": prompt, "stream": False},
            timeout=60,
        )
        r.raise_for_status()
        return r.json().get("response", "Could not generate interpretation.").strip()
    except Exception as e:
        return f"AI unavailable: {str(e)}"


@app.route("/")
def index():
    """List all dreams."""
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM dreams ORDER BY created_at DESC")
            dreams = cur.fetchall()
    return render_template("index.html", dreams=dreams)


@app.route("/add", methods=["GET", "POST"])
def add():
    """Add a new dream."""
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        if content:
            with get_db() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "INSERT INTO dreams (content) VALUES (%s) RETURNING id",
                        (content,),
                    )
                    dream_id = cur.fetchone()["id"]
                    conn.commit()
            return redirect(url_for("interpret", id=dream_id))
    return render_template("add.html")


@app.route("/interpret/<int:id>")
def interpret(id):
    """Generate and save AI interpretation for a dream."""
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM dreams WHERE id = %s", (id,))
            dream = cur.fetchone()
    if not dream:
        return redirect(url_for("index"))

    interpretation = get_interpretation(dream["content"])

    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE dreams SET interpretation = %s WHERE id = %s",
                (interpretation, id),
            )
            conn.commit()

    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
