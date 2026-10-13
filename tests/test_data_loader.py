"""
test_data_loader.py — Tests for scheme loading and query engine.
"""

import tempfile
import os
import gc
import pytest
from utils.data_loader import (
    load_schemes,
    filter_schemes,
    get_structured_schemes,
)
from data.database import init_db, get_default_seed_path


@pytest.fixture
def temp_db_path():
    """Provides a temporary SQLite database file for testing."""
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    # Initialize schema and seed data, then ensure connection is closed
    conn = init_db(db_path=path, seed_path=get_default_seed_path())
    conn.close()

    yield path

    # Garbage collect to release any Windows file handles before deletion
    gc.collect()
    try:
        if os.path.exists(path):
            os.remove(path)
    except PermissionError:
        pass  # On Windows, temp cleaner handles remaining files


def test_load_schemes_dataframe():
    """Verify load_schemes returns a valid DataFrame with required columns."""
    df = load_schemes()
    assert not df.empty
    assert "scheme_name" in df.columns
    assert "official_link" in df.columns
    assert "data_verified" in df.columns


def test_filter_schemes_dataframe():
    """Verify DataFrame filtering logic."""
    df = load_schemes()
    # Test Beed + Financial Aid
    filtered = filter_schemes(df, district="Beed", assistance_type="Financial Aid")
    assert not filtered.empty
    scheme_names = filtered["scheme_name"].tolist()
    assert "PM-KISAN Samman Nidhi" in scheme_names


def test_get_structured_schemes_all(temp_db_path):
    """Verify get_structured_schemes returns nested structures."""
    schemes = get_structured_schemes(db_path=temp_db_path)
    assert len(schemes) >= 7

    first = schemes[0]
    assert "scheme_name" in first
    assert "eligibility_conditions" in first
    assert isinstance(first["eligibility_conditions"], list)
    assert "documents" in first
    assert isinstance(first["documents"], list)


def test_get_structured_schemes_verified_only(temp_db_path):
    """Verify that verified_only=True strictly filters out unverified sample data."""
    schemes = get_structured_schemes(verified_only=True, db_path=temp_db_path)
    assert len(schemes) >= 3
    for s in schemes:
        assert s["data_verified"] is True
        assert s["last_verified_date"] is not None
        assert s["verification_source"] is not None


def test_get_structured_schemes_criteria_filtering(temp_db_path):
    """Verify multi-criteria filtering for farmer query."""
    # Test: District = Beed, Crop = Soybean, Assistance = Financial Aid, Insurance = No
    results = get_structured_schemes(
        district="Beed",
        crops=["Kharif: Soybean"],
        assistance_type="Financial Aid",
        has_insurance="No",
        verified_only=False,
        db_path=temp_db_path,
    )
    names = [s["scheme_name"] for s in results]
    assert "PM-KISAN Samman Nidhi" in names

