import pytest

from app import ledger


@pytest.fixture()
def conn(tmp_path):
    conn = ledger.connect(tmp_path / "test.db")
    yield conn
    conn.close()


def test_record_returns_ids(conn):
    assert ledger.record(conn, "ops", 1250, "printer paper") == 1
    assert ledger.record(conn, "ops", -150) == 2


def test_balance_sums_only_the_account(conn):
    ledger.record(conn, "ops", 1000)
    ledger.record(conn, "travel", 5000)
    ledger.record(conn, "ops", -250)
    assert ledger.balance(conn, "ops") == 750
    assert ledger.balance(conn, "travel") == 5000


def test_balance_of_unknown_account_is_zero(conn):
    assert ledger.balance(conn, "nothing") == 0
