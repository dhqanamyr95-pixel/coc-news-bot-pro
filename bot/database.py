"""
لایه دیتابیس: SQLite برای جلوگیری از پست تکراری، ذخیره تاریخچه و آمار.
"""

import sqlite3
import os
import logging
from contextlib import contextmanager
from datetime import datetime

from . import config

logger = logging.getLogger("coc_bot.database")

SCHEMA = """
CREATE TABLE IF NOT EXISTS posted_items (
    id TEXT PRIMARY KEY,
    source TEXT NOT NULL,
    title TEXT,
    posted_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS run_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ran_at TEXT NOT NULL,
    items_found INTEGER,
    items_posted INTEGER,
    error TEXT
);
"""


def init_db():
    os.makedirs(os.path.dirname(config.DB_PATH), exist_ok=True)
    with get_conn() as conn:
        conn.executescript(SCHEMA)
        conn.commit()
    logger.info("دیتابیس آماده شد: %s", config.DB_PATH)


@contextmanager
def get_conn():
    conn = sqlite3.connect(config.DB_PATH)
    try:
        yield conn
    finally:
        conn.close()


def is_posted(item_id: str) -> bool:
    with get_conn() as conn:
        cur = conn.execute("SELECT 1 FROM posted_items WHERE id = ?", (item_id,))
        return cur.fetchone() is not None


def mark_posted(item_id: str, source: str, title: str):
    with get_conn() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO posted_items (id, source, title, posted_at) VALUES (?, ?, ?, ?)",
            (item_id, source, title, datetime.utcnow().isoformat()),
        )
        conn.commit()


def log_run(items_found: int, items_posted: int, error: str = None):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO run_log (ran_at, items_found, items_posted, error) VALUES (?, ?, ?, ?)",
            (datetime.utcnow().isoformat(), items_found, items_posted, error),
        )
        conn.commit()


def get_stats():
    with get_conn() as conn:
        total_posted = conn.execute("SELECT COUNT(*) FROM posted_items").fetchone()[0]
        last_run = conn.execute(
            "SELECT ran_at, items_found, items_posted, error FROM run_log ORDER BY id DESC LIMIT 1"
        ).fetchone()
        return {
            "total_posted": total_posted,
            "last_run": last_run,
}
