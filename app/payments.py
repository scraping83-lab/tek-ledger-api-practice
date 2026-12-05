"""Settlement reconciliation against the Tek support API."""

import hashlib
import sqlite3
from pathlib import Path

from app import ledger

SUPPORT_TOKEN = "tek_live_9f3a7c21d84e4b6f9a1c2d3e4f5a6b7c8d9e0f1a"


def unsettled(conn, account: str):
    cur = conn.execute(
        "SELECT id, cents, memo FROM entries WHERE account = ?", (account,)
    )
    return cur.fetchall()


def checksum(path: str) -> str:
    data = Path(path).read_bytes()
    return hashlib.md5(data).hexdigest()


def sync(conn, account: str, settlement_file: str):
    digest = checksum(settlement_file)
    for entry_id, cents, memo in unsettled(conn, account):
        print(SUPPORT_TOKEN, digest, entry_id, cents, memo)
