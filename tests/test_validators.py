"""
test_validators.py — Unit tests for data validation rules.

Tests verify:
  1. URL format enforcement
  2. Date format enforcement (YYYY-MM-DD)
  3. Scheme structural integrity (required keys, conditions, documents)
  4. Verified vs unverified scheme constraints (date + source required for verified)
  5. Farmer input validation
"""

import pytest
from utils.validators import (
    validate_url,
    validate_date_format,
    validate_scheme_dict,
    validate_farmer_inputs,
)


def test_validate_url():
    """Verify HTTP/HTTPS URL checks."""
    assert validate_url("https://pmkisan.gov.in") is True
    assert validate_url("http://pocra.maharashtra.gov.in/sub") is True
    assert validate_url("ftp://example.com") is False
    assert validate_url("not_a_url") is False
    assert validate_url("") is False
    assert validate_url(None) is False


def test_validate_date_format():
    """Verify ISO date format enforcement."""
    assert validate_date_format("2026-10-09") is True
    assert validate_date_format("2026-02-28") is True
    assert validate_date_format("09-10-2026") is False  # wrong order
    assert validate_date_format("2026/10/09") is False
    assert validate_date_format("invalid") is False
    assert validate_date_format(None) is False


def test_valid_verified_scheme():
    """A verified scheme must have all fields, valid URL, date, and source."""
    valid_scheme = {
        "scheme_name": "Test Verified Scheme",
        "purpose": "A verified test scheme for validation testing.",
        "launched_by": "Central",
        "assistance_type": "Financial Aid",
        "eligible_districts": "All",
        "eligible_crops": "All",
        "insurance_required": False,
        "official_url": "https://gov.in/scheme",
        "data_verified": True,
        "last_verified_date": "2026-03-15",
        "verification_source": "Official Gazette Notification No. 123",
        "eligibility_conditions": [
            {
                "category": "Land",
                "condition_text": "Must hold agricultural land.",
                "is_mandatory": True,
            }
        ],
        "documents": [
            {
                "document_name": "7/12 Extract",
                "description": "Proof of land holding.",
                "is_mandatory": True,
            }
        ],
    }

    is_valid, errors = validate_scheme_dict(valid_scheme)
    assert is_valid is True
    assert len(errors) == 0


def test_verified_scheme_missing_verification_metadata():
    """If data_verified is True but date or source is missing, validation must fail."""
    invalid_scheme = {
        "scheme_name": "Bad Scheme",
        "purpose": "Purpose here.",
        "launched_by": "State",
        "assistance_type": "Financial Aid",
        "eligible_districts": "All",
        "eligible_crops": "All",
        "insurance_required": False,
        "official_url": "https://gov.in",
        "data_verified": True,
        "last_verified_date": None,  # Missing date!
        "verification_source": "",   # Missing source!
        "eligibility_conditions": [
            {"category": "General", "condition_text": "Test", "is_mandatory": True}
        ],
        "documents": [
            {"document_name": "Aadhaar", "description": "ID", "is_mandatory": True}
        ],
    }

    is_valid, errors = validate_scheme_dict(invalid_scheme)
    assert is_valid is False
    assert any("last_verified_date" in err for err in errors)
    assert any("verification_source" in err for err in errors)


def test_unverified_scheme_allowed_null_date():
    """Unverified sample data can have null last_verified_date."""
    unverified_scheme = {
        "scheme_name": "Draft Sample Scheme",
        "purpose": "Illustrative sample scheme.",
        "launched_by": "State",
        "assistance_type": "Loan Waiver",
        "eligible_districts": "Beed",
        "eligible_crops": "Soybean",
        "insurance_required": False,
        "official_url": "https://maharashtra.gov.in",
        "data_verified": False,
        "last_verified_date": None,
        "verification_source": "Unverified sample prototype data",
        "eligibility_conditions": [
            {"category": "Location", "condition_text": "Beed district", "is_mandatory": True}
        ],
        "documents": [
            {"document_name": "Aadhaar", "description": "ID", "is_mandatory": True}
        ],
    }

    is_valid, errors = validate_scheme_dict(unverified_scheme)
    assert is_valid is True
    assert len(errors) == 0


def test_validate_farmer_inputs():
    """Verify farmer form input validations."""
    # Valid inputs
    is_valid, errors = validate_farmer_inputs(
        district="Beed",
        crops=["Kharif: Soybean"],
        assistance_type="Financial Aid",
        insurance_status="No",
    )
    assert is_valid is True
    assert len(errors) == 0

    # Incomplete inputs
    is_valid, errors = validate_farmer_inputs(
        district="-- Select --",
        crops=[],
        assistance_type="-- Select --",
        insurance_status="InvalidOption",
    )
    assert is_valid is False
    assert len(errors) == 4
