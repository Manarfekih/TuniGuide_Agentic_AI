import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_DIR = ROOT / "data"
DB_PATH = DB_DIR / "agentic_tourism.db"

def main():
    DB_DIR.mkdir(exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript((ROOT / "database/schema.sql").read_text(encoding="utf-8"))
        conn.executescript((ROOT / "database/seed.sql").read_text(encoding="utf-8"))
    print(f"Database ready: {DB_PATH}")
    print("Note: visitor statistics are synthetic data.")

if __name__ == "__main__":
    main()
