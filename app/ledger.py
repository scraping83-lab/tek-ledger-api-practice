import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "ledger.db"


def connect(path=DB_PATH):
    path.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS entries ("
        "id INTEGER PRIMARY KEY, account TEXT NOT NULL, "
        "cents INTEGER NOT NULL, memo TEXT)"
    )
    return conn


def record(conn, account: str, cents: int, memo: str = "") -> int:
    cur = conn.execute(
        "INSERT INTO entries (account, cents, memo) VALUES (?, ?, ?)",
        (account, cents, memo),
    )
    conn.commit()
    return cur.lastrowid


def balance(conn, account: str) -> int:
    row = conn.execute(
        "SELECT COALESCE(SUM(cents), 0) FROM entries WHERE account = ?", (account,)
    ).fetchone()
    return row[0]
