"""
test_database.py — Tests for SQLite database creation, seeding, and querying.

Uses an in-memory SQLite database (:memory:) to guarantee test isolation.
"""

import sqlite3
import pytest
from data.database import (
    get_connection,
    create_tables,
    seed_database,
    get_scheme_full_details,
    fetch_all_schemes_with_details,
    get_default_seed_path,
)


@pytest.fixture
def mem_db():
    """Provides a fresh in-memory SQLite database with tables created."""
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    create_tables(conn)
    yield conn
    conn.close()


def test_create_tables(mem_db):
    """Ensure all required tables are created in SQLite."""
    cursor = mem_db.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [r["name"] for r in cursor.fetchall()]
    assert "schemes" in tables
    assert "eligibility_conditions" in tables
    assert "documents" in tables


def test_seed_database(mem_db):
    """Ensure seed_database parses seed_schemes.json and populates all tables."""
    count = seed_database(mem_db, get_default_seed_path())
    assert count >= 7  # All valid schemes should be inserted

    cursor = mem_db.cursor()

    # Check schemes count
    cursor.execute("SELECT COUNT(*) FROM schemes;")
    assert cursor.fetchone()[0] == count

    # Check child tables were populated
    cursor.execute("SELECT COUNT(*) FROM eligibility_conditions;")
    assert cursor.fetchone()[0] > 0

    cursor.execute("SELECT COUNT(*) FROM documents;")
    assert cursor.fetchone()[0] > 0


def test_get_scheme_full_details(mem_db):
    """Verify that get_scheme_full_details joins conditions and documents properly."""
    seed_database(mem_db, get_default_seed_path())

    # Get PM-KISAN (should be present)
    cursor = mem_db.cursor()
    cursor.execute(
        "SELECT scheme_id FROM schemes WHERE scheme_name = 'PM-KISAN Samman Nidhi';"
    )
    scheme_id = cursor.fetchone()[0]

    scheme = get_scheme_full_details(scheme_id, mem_db)
    assert scheme is not None
    assert scheme["scheme_name"] == "PM-KISAN Samman Nidhi"
    assert scheme["data_verified"] is True
    assert scheme["last_verified_date"] is not None
    assert len(scheme["eligibility_conditions"]) >= 3
    assert len(scheme["documents"]) >= 3

    # Check condition structure
    first_cond = scheme["eligibility_conditions"][0]
    assert "category" in first_cond
    assert "condition_text" in first_cond
    assert "is_mandatory" in first_cond

    # Check document structure
    first_doc = scheme["documents"][0]
    assert "document_name" in first_doc
    assert "is_mandatory" in first_doc


def test_fetch_verified_only(mem_db):
    """Ensure verified_only flag filters correctly."""
    seed_database(mem_db, get_default_seed_path())

    all_schemes = fetch_all_schemes_with_details(mem_db, verified_only=False)
    assert len(all_schemes) >= 7

    verified_schemes = fetch_all_schemes_with_details(mem_db, verified_only=True)
    assert len(verified_schemes) >= 3
    for s in verified_schemes:
        assert s["data_verified"] is True

        assert s["data_verified"] is True
        assert s["last_verified_date"] is not None
