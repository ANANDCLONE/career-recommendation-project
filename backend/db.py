"""
Database connection helper using SQLite3.
Uses Flask's `g` for per-request connection reuse with a 30s timeout
to prevent "database is locked" errors under concurrent access.
"""
import sqlite3
import os
from flask import g

DB_PATH = os.path.join(os.path.dirname(__file__), 'careerpath.db')


def get_db_connection():
    """
    Return the per-request SQLite connection stored in Flask's g.
    Creates a new one (with WAL mode + FK enforcement + 30s timeout)
    if none exists yet for this request.
    """
    if 'db' not in g:
        g.db = sqlite3.connect(
            DB_PATH,
            timeout=30,          # wait up to 30s for a lock to clear
            check_same_thread=False
        )
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA journal_mode=WAL")
        g.db.execute("PRAGMA foreign_keys=ON")
        g.db.execute("PRAGMA busy_timeout=30000")  # extra safety (ms)
    return g.db


def close_db(e=None):
    """Close the per-request connection if it was opened."""
    db = g.pop('db', None)
    if db is not None:
        db.close()


def dict_from_row(row):
    """Convert a sqlite3.Row to a plain dict."""
    return dict(row) if row else None


def rows_to_dicts(rows):
    """Convert a list of sqlite3.Row to plain dicts."""
    return [dict(r) for r in rows]

