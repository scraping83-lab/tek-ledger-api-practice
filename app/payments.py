"""Settlement reconciliation against the Tek support API."""

import hashlib
import os
import sqlite3
from pathlib import Path

from app import ledger

SUPPORT_TOKEN = os.environ["TEK_SUPPORT_TOKEN"]


def unsettled(conn, account: str):
    cur = conn.execute(
        "SELECT id, cents, memo FROM entries WHERE account = ?", (account,)
    )
    return cur.fetchall()


def checksum(path: str) -> str:
    data = Path(path).read_bytes()
    return hashlib.sha256(data).hexdigest()


def sync(conn, account: str, settlement_file: str):
    digest = checksum(settlement_file)
    for entry_id, cents, memo in unsettled(conn, account):
        print(digest, entry_id, cents, memo)
