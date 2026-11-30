"""Servidor de la Radio de Trinchera: sirve el sitio y la API REST.
Solo usa la biblioteca estándar de Python. Uso:
    python backend/server.py
y abre http://localhost:8000
"""
import json
import sqlite3
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DB = ROOT / "database" / "radio.db"

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def _json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/leyes":
            con = db()
            rows = [dict(r) for r in con.execute("SELECT * FROM leyes ORDER BY id")]
            con.close()
            return self._json(rows)
        if path == "/api/materiales":
            con = db()
            rows = [dict(r) for r in con.execute("SELECT * FROM materiales ORDER BY id")]
            con.close()
            return self._json(rows)
        if path == "/api/pruebas":
            con = db()
            rows = [dict(r) for r in con.execute("SELECT * FROM pruebas ORDER BY id DESC")]
            con.close()
            return self._json(rows)
        return super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path != "/api/pruebas":
            return self._json({"error": "Ruta no encontrada"}, status=404)
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        con = db()
        cur = con.execute(
            "INSERT INTO pruebas (antena_m, vueltas_bobina, estacion, frecuencia_khz, se_escucho, intensidad)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (data.get("antena_m"), data.get("vueltas_bobina"), data.get("estacion"),
             data.get("frecuencia_khz"), 1 if data.get("se_escucho") else 0,
             data.get("intensidad", 3)),
        )
        con.commit()
        row = con.execute("SELECT * FROM pruebas WHERE id = ?", (cur.lastrowid,)).fetchone()
        con.close()
        return self._json(dict(row), status=201)

if __name__ == "__main__":
    from init_db import init_db
    init_db()
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
