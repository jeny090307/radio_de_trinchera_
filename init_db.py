import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "database" / "radio.db"
SCHEMA = HERE.parent / "database" / "schema.sql"

def init_db():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA.read_text(encoding="utf-8"))
    con.commit()
    leyes = con.execute("SELECT COUNT(*) FROM leyes").fetchone()[0]
    materiales = con.execute("SELECT COUNT(*) FROM materiales").fetchone()[0]
    pruebas = con.execute("SELECT COUNT(*) FROM pruebas").fetchone()[0]
    con.close()
    print(f"leyes={leyes} materiales={materiales} pruebas={pruebas}")
    return leyes, materiales, pruebas

if __name__ == "__main__":
    init_db()
