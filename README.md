# Library Management System
**Student:** [Full name]  **Group:** [Group]

A Flask + SQLite prototype for a small library: book catalogue/search, member registration, checkout, return, loan history and overdue status.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. Database `library.db` is created automatically.

## Tests
```bash
python -m unittest discover -s tests -v
```

Replace the name/group placeholders. This is an academic prototype: authentication, CSRF protection, fines, reservations, barcode support and production deployment hardening are out of scope. Run and verify the project yourself before submission; create genuine Git commits/branches under your account.
