"""
database.py — Unified Database Manager (SQLite & PostgreSQL) for DroughtSahayak AI.

This module sets up and manages the relational schema:
  - Table: schemes (Core details, relief category, source type, talukas, period, verification)
  - Table: eligibility_conditions (Criteria linked to schemes)
  - Table: documents (Document checklist linked to schemes)

Supports dual modes:
  1. SQLite (Default, zero setup for local development and automated testing).
  2. PostgreSQL (Production-ready for cloud deployments via environment variables).
"""

import sqlite3
import json
import os
from typing import List, Dict, Any, Optional, Union

from utils.validators import validate_scheme_dict
from data.db_config import (
    get_db_config,
    is_postgres_configured,
    get_postgres_connection_params,
)

# Optional psycopg2 import for PostgreSQL
try:
    import psycopg2
    import psycopg2.extras

    PSYCOPG2_AVAILABLE = True
except ImportError:
    PSYCOPG2_AVAILABLE = False


DEFAULT_DB_FILENAME = "drought_sahayak.db"


def get_default_db_path() -> str:
    """Returns the default filesystem path to the SQLite database."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "data", DEFAULT_DB_FILENAME)


def get_default_seed_path() -> str:
    """Returns the default filesystem path to the seed JSON file."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "data", "seed_schemes.json")


def is_postgres_connection(conn: Any) -> bool:
    """Checks if the given connection object is a PostgreSQL connection."""
    if not PSYCOPG2_AVAILABLE:
        return False
    return isinstance(conn, psycopg2.extensions.connection)


def get_connection(
    db_path: Optional[str] = None, force_sqlite: bool = False
) -> Union[sqlite3.Connection, Any]:
    """
    Connects to the database (PostgreSQL if configured, otherwise SQLite).
    """
    if force_sqlite or (db_path is not None and not is_postgres_configured()):
        if db_path is None:
            db_path = get_default_db_path()
        conn = sqlite3.connect(db_path)
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.row_factory = sqlite3.Row
        return conn

    if is_postgres_configured() and PSYCOPG2_AVAILABLE:
        try:
            params = get_postgres_connection_params()
            conn = psycopg2.connect(
                **params, cursor_factory=psycopg2.extras.DictCursor
            )
            return conn
        except Exception as e:
            print(f"⚠️ PostgreSQL connection failed ({e}). Falling back to SQLite.")

    if db_path is None:
        db_path = get_default_db_path()
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn


def _migrate_sqlite_columns_if_needed(cursor: sqlite3.Cursor) -> None:
    """Safely adds missing columns to existing SQLite schemes table if needed."""
    cursor.execute("PRAGMA table_info(schemes);")
    existing_cols = {row[1] for row in cursor.fetchall()}

    columns_to_add = [
        ("category", "TEXT DEFAULT 'General Agriculture Assistance'"),
        ("source_type", "TEXT DEFAULT 'Government Resolution'"),
        ("eligible_talukas", "TEXT DEFAULT 'All'"),
        ("effective_period", "TEXT DEFAULT 'Active'"),
        ("is_expired", "INTEGER DEFAULT 0"),
    ]

    for col_name, col_type in columns_to_add:
        if col_name not in existing_cols:
            try:
                cursor.execute(f"ALTER TABLE schemes ADD COLUMN {col_name} {col_type};")
            except Exception:
                pass


def create_tables(conn: Union[sqlite3.Connection, Any]) -> None:
    """
    Creates the relational schema with foreign key constraints.
    Supports both SQLite and PostgreSQL syntax.
    """
    cursor = conn.cursor()

    if is_postgres_connection(conn):
        # PostgreSQL Schema
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS schemes (
                scheme_id SERIAL PRIMARY KEY,
                scheme_name VARCHAR(255) NOT NULL UNIQUE,
                purpose TEXT NOT NULL,
                launched_by VARCHAR(255) NOT NULL,
                assistance_type VARCHAR(100) NOT NULL,
                category VARCHAR(150) NOT NULL DEFAULT 'General Agriculture Assistance',
                source_type VARCHAR(150) NOT NULL DEFAULT 'Government Resolution',
                eligible_districts TEXT NOT NULL,
                eligible_talukas TEXT NOT NULL DEFAULT 'All',
                eligible_crops TEXT NOT NULL,
                effective_period VARCHAR(150) NOT NULL DEFAULT 'Active',
                is_expired SMALLINT NOT NULL DEFAULT 0,
                insurance_required SMALLINT NOT NULL DEFAULT 0,
                official_url TEXT NOT NULL,
                data_verified SMALLINT NOT NULL DEFAULT 0,
                last_verified_date VARCHAR(20),
                verification_source VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS eligibility_conditions (
                condition_id SERIAL PRIMARY KEY,
                scheme_id INTEGER NOT NULL REFERENCES schemes(scheme_id) ON DELETE CASCADE,
                category VARCHAR(100) NOT NULL,
                condition_text TEXT NOT NULL,
                is_mandatory SMALLINT NOT NULL DEFAULT 1
            );
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                document_id SERIAL PRIMARY KEY,
                scheme_id INTEGER NOT NULL REFERENCES schemes(scheme_id) ON DELETE CASCADE,
                document_name VARCHAR(255) NOT NULL,
                description TEXT,
                is_mandatory SMALLINT NOT NULL DEFAULT 1
            );
            """
        )
    else:
        # SQLite Schema
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS schemes (
                scheme_id INTEGER PRIMARY KEY AUTOINCREMENT,
                scheme_name TEXT NOT NULL UNIQUE,
                purpose TEXT NOT NULL,
                launched_by TEXT NOT NULL,
                assistance_type TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'General Agriculture Assistance',
                source_type TEXT NOT NULL DEFAULT 'Government Resolution',
                eligible_districts TEXT NOT NULL,
                eligible_talukas TEXT NOT NULL DEFAULT 'All',
                eligible_crops TEXT NOT NULL,
                effective_period TEXT NOT NULL DEFAULT 'Active',
                is_expired INTEGER NOT NULL DEFAULT 0,
                insurance_required INTEGER NOT NULL DEFAULT 0,
                official_url TEXT NOT NULL,
                data_verified INTEGER NOT NULL DEFAULT 0,
                last_verified_date TEXT,
                verification_source TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        _migrate_sqlite_columns_if_needed(cursor)

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS eligibility_conditions (
                condition_id INTEGER PRIMARY KEY AUTOINCREMENT,
                scheme_id INTEGER NOT NULL,
                category TEXT NOT NULL,
                condition_text TEXT NOT NULL,
                is_mandatory INTEGER NOT NULL DEFAULT 1,
                FOREIGN KEY (scheme_id) REFERENCES schemes(scheme_id) ON DELETE CASCADE
            );
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                document_id INTEGER PRIMARY KEY AUTOINCREMENT,
                scheme_id INTEGER NOT NULL,
                document_name TEXT NOT NULL,
                description TEXT,
                is_mandatory INTEGER NOT NULL DEFAULT 1,
                FOREIGN KEY (scheme_id) REFERENCES schemes(scheme_id) ON DELETE CASCADE
            );
            """
        )

    conn.commit()


def seed_database(
    conn: Union[sqlite3.Connection, Any], seed_path: Optional[str] = None
) -> int:
    """
    Loads scheme records from JSON and inserts them into SQLite or PostgreSQL.
    Validates each scheme before inserting.
    Returns the count of inserted schemes.
    """
    if seed_path is None:
        seed_path = get_default_seed_path()

    if not os.path.exists(seed_path):
        raise FileNotFoundError(f"Seed file not found at: {seed_path}")

    with open(seed_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    schemes = data.get("schemes", [])
    inserted_count = 0

    cursor = conn.cursor()
    is_pg = is_postgres_connection(conn)

    for scheme in schemes:
        is_valid, errors = validate_scheme_dict(scheme)
        if not is_valid:
            print(f"Skipping invalid scheme '{scheme.get('scheme_name')}': {errors}")
            continue

        category = scheme.get("category", "General Agriculture Assistance").strip()
        source_type = scheme.get("source_type", "Government Resolution").strip()
        eligible_talukas = scheme.get("eligible_talukas", "All").strip()
        effective_period = scheme.get("effective_period", "Active").strip()
        is_expired = 1 if scheme.get("is_expired") else 0

        if is_pg:
            # PostgreSQL upsert
            cursor.execute(
                """
                INSERT INTO schemes (
                    scheme_name, purpose, launched_by, assistance_type,
                    category, source_type, eligible_districts, eligible_talukas,
                    eligible_crops, effective_period, is_expired,
                    insurance_required, official_url, data_verified,
                    last_verified_date, verification_source
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (scheme_name) DO UPDATE SET
                    purpose = EXCLUDED.purpose,
                    launched_by = EXCLUDED.launched_by,
                    assistance_type = EXCLUDED.assistance_type,
                    category = EXCLUDED.category,
                    source_type = EXCLUDED.source_type,
                    eligible_districts = EXCLUDED.eligible_districts,
                    eligible_talukas = EXCLUDED.eligible_talukas,
                    eligible_crops = EXCLUDED.eligible_crops,
                    effective_period = EXCLUDED.effective_period,
                    is_expired = EXCLUDED.is_expired,
                    insurance_required = EXCLUDED.insurance_required,
                    official_url = EXCLUDED.official_url,
                    data_verified = EXCLUDED.data_verified,
                    last_verified_date = EXCLUDED.last_verified_date,
                    verification_source = EXCLUDED.verification_source
                RETURNING scheme_id;
                """,
                (
                    scheme["scheme_name"].strip(),
                    scheme["purpose"].strip(),
                    scheme["launched_by"].strip(),
                    scheme["assistance_type"].strip(),
                    category,
                    source_type,
                    scheme["eligible_districts"].strip(),
                    eligible_talukas,
                    scheme["eligible_crops"].strip(),
                    effective_period,
                    is_expired,
                    1 if scheme.get("insurance_required") else 0,
                    scheme["official_url"].strip(),
                    1 if scheme.get("data_verified") else 0,
                    scheme.get("last_verified_date"),
                    scheme.get("verification_source", "").strip(),
                ),
            )
            scheme_id = cursor.fetchone()[0]

            cursor.execute("DELETE FROM eligibility_conditions WHERE scheme_id = %s;", (scheme_id,))
            cursor.execute("DELETE FROM documents WHERE scheme_id = %s;", (scheme_id,))

            for cond in scheme.get("eligibility_conditions", []):
                cursor.execute(
                    """
                    INSERT INTO eligibility_conditions (
                        scheme_id, category, condition_text, is_mandatory
                    ) VALUES (%s, %s, %s, %s);
                    """,
                    (
                        scheme_id,
                        cond["category"].strip(),
                        cond["condition_text"].strip(),
                        1 if cond.get("is_mandatory", True) else 0,
                    ),
                )

            for doc in scheme.get("documents", []):
                cursor.execute(
                    """
                    INSERT INTO documents (
                        scheme_id, document_name, description, is_mandatory
                    ) VALUES (%s, %s, %s, %s);
                    """,
                    (
                        scheme_id,
                        doc["document_name"].strip(),
                        doc.get("description", "").strip(),
                        1 if doc.get("is_mandatory", True) else 0,
                    ),
                )

        else:
            # SQLite upsert
            cursor.execute(
                """
                INSERT OR REPLACE INTO schemes (
                    scheme_name, purpose, launched_by, assistance_type,
                    category, source_type, eligible_districts, eligible_talukas,
                    eligible_crops, effective_period, is_expired,
                    insurance_required, official_url, data_verified,
                    last_verified_date, verification_source
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    scheme["scheme_name"].strip(),
                    scheme["purpose"].strip(),
                    scheme["launched_by"].strip(),
                    scheme["assistance_type"].strip(),
                    category,
                    source_type,
                    scheme["eligible_districts"].strip(),
                    eligible_talukas,
                    scheme["eligible_crops"].strip(),
                    effective_period,
                    is_expired,
                    1 if scheme.get("insurance_required") else 0,
                    scheme["official_url"].strip(),
                    1 if scheme.get("data_verified") else 0,
                    scheme.get("last_verified_date"),
                    scheme.get("verification_source", "").strip(),
                ),
            )
            scheme_id = cursor.lastrowid

            cursor.execute("DELETE FROM eligibility_conditions WHERE scheme_id = ?;", (scheme_id,))
            cursor.execute("DELETE FROM documents WHERE scheme_id = ?;", (scheme_id,))

            for cond in scheme.get("eligibility_conditions", []):
                cursor.execute(
                    """
                    INSERT INTO eligibility_conditions (
                        scheme_id, category, condition_text, is_mandatory
                    ) VALUES (?, ?, ?, ?);
                    """,
                    (
                        scheme_id,
                        cond["category"].strip(),
                        cond["condition_text"].strip(),
                        1 if cond.get("is_mandatory", True) else 0,
                    ),
                )

            for doc in scheme.get("documents", []):
                cursor.execute(
                    """
                    INSERT INTO documents (
                        scheme_id, document_name, description, is_mandatory
                    ) VALUES (?, ?, ?, ?);
                    """,
                    (
                        scheme_id,
                        doc["document_name"].strip(),
                        doc.get("description", "").strip(),
                        1 if doc.get("is_mandatory", True) else 0,
                    ),
                )

        inserted_count += 1

    conn.commit()
    return inserted_count


def init_db(
    db_path: Optional[str] = None, seed_path: Optional[str] = None, force_sqlite: bool = False
) -> Union[sqlite3.Connection, Any]:
    """
    Initializes the database: connects, creates tables, and seeds if table is empty.
    """
    conn = get_connection(db_path=db_path, force_sqlite=force_sqlite)
    create_tables(conn)

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM schemes;")
    row = cursor.fetchone()
    count = row[0] if row else 0

    if count == 0:
        seed_database(conn, seed_path)

    return conn


def get_scheme_full_details(
    scheme_id: int, conn: Union[sqlite3.Connection, Any]
) -> Optional[Dict[str, Any]]:
    """
    Retrieves full scheme details including joined eligibility conditions and document checklist.
    """
    cursor = conn.cursor()
    is_pg = is_postgres_connection(conn)
    param_placeholder = "%s" if is_pg else "?"

    cursor.execute(
        f"SELECT * FROM schemes WHERE scheme_id = {param_placeholder};",
        (scheme_id,),
    )
    row = cursor.fetchone()
    if not row:
        return None

    scheme = dict(row)
    scheme["insurance_required"] = bool(scheme["insurance_required"])
    scheme["data_verified"] = bool(scheme["data_verified"])
    scheme["is_expired"] = bool(scheme.get("is_expired", 0))

    cursor.execute(
        f"""
        SELECT condition_id, category, condition_text, is_mandatory
        FROM eligibility_conditions
        WHERE scheme_id = {param_placeholder}
        ORDER BY is_mandatory DESC, category ASC;
        """,
        (scheme_id,),
    )
    scheme["eligibility_conditions"] = [
        {
            "condition_id": r["condition_id"],
            "category": r["category"],
            "condition_text": r["condition_text"],
            "is_mandatory": bool(r["is_mandatory"]),
        }
        for r in cursor.fetchall()
    ]

    cursor.execute(
        f"""
        SELECT document_id, document_name, description, is_mandatory
        FROM documents
        WHERE scheme_id = {param_placeholder}
        ORDER BY is_mandatory DESC, document_name ASC;
        """,
        (scheme_id,),
    )
    scheme["documents"] = [
        {
            "document_id": r["document_id"],
            "document_name": r["document_name"],
            "description": r["description"],
            "is_mandatory": bool(r["is_mandatory"]),
        }
        for r in cursor.fetchall()
    ]

    return scheme


def fetch_all_schemes_with_details(
    conn: Union[sqlite3.Connection, Any],
    verified_only: bool = False,
    category: Optional[str] = None,
    include_expired: bool = True,
) -> List[Dict[str, Any]]:
    """
    Retrieves schemes with full conditions and documents, with optional category & verification filtering.
    """
    cursor = conn.cursor()
    query = "SELECT scheme_id FROM schemes WHERE 1=1"
    params: List[Any] = []

    if verified_only:
        query += " AND data_verified = 1"

    if not include_expired:
        query += " AND is_expired = 0"

    if category and category != "All Categories":
        is_pg = is_postgres_connection(conn)
        ph = "%s" if is_pg else "?"
        query += f" AND category = {ph}"
        params.append(category)

    query += " ORDER BY data_verified DESC, is_expired ASC, scheme_name ASC;"

    cursor.execute(query, tuple(params))
    scheme_ids = [row["scheme_id"] for row in cursor.fetchall()]
    return [get_scheme_full_details(s_id, conn) for s_id in scheme_ids if s_id]
