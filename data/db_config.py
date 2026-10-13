"""
db_config.py — Database Configuration and Environment Manager for DroughtSahayak AI.

This module provides a unified configuration interface for database connections.
It supports:
  1. SQLite (default, zero external dependency for local development & testing).
  2. PostgreSQL (for production deployments on Render, Supabase, Neon, Railway, Docker, etc.).

Environment Variables:
  - DB_TYPE: "sqlite" (default) or "postgres" / "postgresql"
  - DATABASE_URL: Full connection string (e.g. postgresql://user:pass@host:5432/dbname)
  - DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD: Individual Postgres parameters
  - SQLITE_DB_PATH: Optional custom path for SQLite database file
"""

import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load .env variables if present
load_dotenv()


def get_db_config() -> Dict[str, Any]:
    """
    Parses environment variables and returns a standardized database configuration dictionary.
    """
    database_url = os.getenv("DATABASE_URL", "").strip()
    db_type_env = os.getenv("DB_TYPE", "").strip().lower()

    # Auto-detect postgres if DATABASE_URL starts with postgresql:// or postgres://
    if database_url.startswith("postgresql://") or database_url.startswith("postgres://"):
        db_type = "postgres"
    elif db_type_env in ("postgres", "postgresql", "pgsql"):
        db_type = "postgres"
    else:
        db_type = "sqlite"

    # Default SQLite path
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    default_sqlite_path = os.path.join(base_dir, "data", "drought_sahayak.db")
    sqlite_path = os.getenv("SQLITE_DB_PATH", default_sqlite_path)

    # Postgres parameters
    pg_host = os.getenv("DB_HOST", "localhost")
    pg_port = os.getenv("DB_PORT", "5432")
    pg_name = os.getenv("DB_NAME", "drought_sahayak")
    pg_user = os.getenv("DB_USER", "postgres")
    pg_pass = os.getenv("DB_PASSWORD", "")

    return {
        "db_type": db_type,
        "database_url": database_url,
        "sqlite_path": sqlite_path,
        "pg_host": pg_host,
        "pg_port": pg_port,
        "pg_name": pg_name,
        "pg_user": pg_user,
        "pg_password": pg_pass,
    }


def is_postgres_configured() -> bool:
    """Returns True if PostgreSQL is explicitly configured."""
    config = get_db_config()
    return config["db_type"] == "postgres"


def get_postgres_connection_params() -> Dict[str, Any]:
    """
    Returns connection kwargs suitable for psycopg2.connect().
    """
    config = get_db_config()
    if config["database_url"]:
        # Handle Heroku/Render style 'postgres://' -> 'postgresql://' if needed
        dsn = config["database_url"]
        if dsn.startswith("postgres://"):
            dsn = dsn.replace("postgres://", "postgresql://", 1)
        return {"dsn": dsn}

    return {
        "host": config["pg_host"],
        "port": int(config["pg_port"]) if str(config["pg_port"]).isdigit() else 5432,
        "dbname": config["pg_name"],
        "user": config["pg_user"],
        "password": config["pg_password"],
    }
