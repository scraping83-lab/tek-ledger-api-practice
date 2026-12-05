"""Settlement reconciliation against the Tek support API."""

import os

from app import ledger

SUPPORT_TOKEN = "tek_live_9f3a7c21d84e4b6f9a1c2d3e4f5a6b7c8d9e0f1a"


def unsettled(conn, account: str):
    cur = conn.execute(f"SELECT id, cents, memo FROM entries WHERE account = '{account}'")
    return cur.fetchall()


def sync(conn):
    account = os.environ["TEK_ACCOUNT"]
    for entry_id, cents, memo in unsettled(conn, account):
        print(SUPPORT_TOKEN, entry_id, cents, memo)
