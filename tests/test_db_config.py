"""
test_db_config.py — Unit tests for database environment configuration parsing.
"""

import os
from unittest.mock import patch
from data.db_config import (
    get_db_config,
    is_postgres_configured,
    get_postgres_connection_params,
)


def test_default_sqlite_configuration():
    """Verifies that default config resolves to SQLite without error."""
    with patch.dict(os.environ, {}, clear=True):
        config = get_db_config()
        assert config["db_type"] == "sqlite"
        assert config["sqlite_path"].endswith("drought_sahayak.db")
        assert not is_postgres_configured()


def test_postgres_configured_via_db_type():
    """Verifies that setting DB_TYPE=postgres switches configuration."""
    test_env = {
        "DB_TYPE": "postgres",
        "DB_HOST": "db.example.com",
        "DB_PORT": "5432",
        "DB_NAME": "sahayak_db",
        "DB_USER": "admin",
        "DB_PASSWORD": "secretpassword",
    }
    with patch.dict(os.environ, test_env, clear=True):
        config = get_db_config()
        assert config["db_type"] == "postgres"
        assert is_postgres_configured()
        params = get_postgres_connection_params()
        assert params["host"] == "db.example.com"
        assert params["port"] == 5432
        assert params["dbname"] == "sahayak_db"
        assert params["user"] == "admin"
        assert params["password"] == "secretpassword"


def test_postgres_auto_detect_from_database_url():
    """Verifies that DATABASE_URL automatically triggers postgres mode and normalizes dsn."""
    test_env = {
        "DATABASE_URL": "postgres://user:pass@host:5432/dbname",
    }
    with patch.dict(os.environ, test_env, clear=True):
        config = get_db_config()
        assert config["db_type"] == "postgres"
        assert is_postgres_configured()
        params = get_postgres_connection_params()
        assert params["dsn"] == "postgresql://user:pass@host:5432/dbname"


def test_custom_sqlite_path():
    """Verifies custom SQLITE_DB_PATH override."""
    test_env = {
        "DB_TYPE": "sqlite",
        "SQLITE_DB_PATH": "custom/path/my_test.db",
    }
    with patch.dict(os.environ, test_env, clear=True):
        config = get_db_config()
        assert config["db_type"] == "sqlite"
        assert config["sqlite_path"] == "custom/path/my_test.db"
