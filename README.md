# tek-ledger-api

The book-keeping core of the Tek Home accounting service (Python, SQLite, three tests).

Last quarter a support token was pushed straight to this repository and lived in the history for eleven days. From now on nothing merges without a secret scan and code scanning on every pull request.

- `app/ledger.py`: entries and balances.
- `tests/`: pytest.
- `tests/fixtures/`: the fake support token the tests read (safe by design).
