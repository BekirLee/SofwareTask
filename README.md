# Library Management System
Student: [Nihad Bakirli]  Group: [M666i2]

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
