"""
test_workflow_e2e.py — End-to-End Integration Test for the Complete Farmer-to-Recommendation Journey.

Tests the full lifecycle:
  1. Farmer Distress Input Profile
  2. Input Validation
  3. Rule-Based Transparent Matching Engine (`match_farmer_to_schemes`)
  4. Explainable Rationale ("Why this Matched")
  5. Missing Info & Action Checklist
  6. Document Readiness & Progress Tracking
  7. Grounded RAG Guidance Synthesis
  8. Migration Tool Safety Verification
"""

import os
import pytest
from utils.validators import validate_farmer_inputs
from utils.matcher import match_farmer_to_schemes, ELIGIBILITY_DISCLAIMER
from utils.data_loader import get_structured_schemes
from utils.document_checker import (
    COMMON_FARMER_DOCUMENTS,
    get_documents_for_scheme,
)
from utils.rag_engine import generate_answer
from data.migrate_sqlite_to_postgres import migrate_to_postgres


def test_full_farmer_journey_beed_soybean_drought():
    """
    Simulates a drought-affected farmer from Beed growing Soybean
    seeking crop loss assistance with active crop insurance.
    """
    # 1. Step 1: Input Setup
    district = "Beed"
    crops = ["Kharif: Soybean", "Kharif: Cotton"]
    assistance_type = "Crop Insurance"
    problem = "Crop loss due to drought / unseasonal dry spell"
    insurance_status = "Yes"

    # 2. Step 2: Validate Farmer Input
    is_valid, validation_errors = validate_farmer_inputs(
        district=district,
        crops=crops,
        assistance_type=assistance_type,
        insurance_status=insurance_status,
    )
    assert is_valid is True
    assert len(validation_errors) == 0

    # 3. Step 3: Run Explainable Rule Matching Engine
    report = match_farmer_to_schemes(
        district=district,
        crops=crops,
        assistance_type=assistance_type,
        insurance_status=insurance_status,
        farmer_problem=problem,
        verified_only=True,
    )

    # 4. Step 4: Verify Match Results
    assert report.has_matches is True
    assert report.total_matches > 0
    scheme_names = [m.scheme_name for m in report.matches]

    # PMFBY must be recommended for crop loss with insurance
    assert any("PM Fasal Bima" in name or "PMFBY" in name for name in scheme_names)


    # 5. Step 5: Verify Explainability & Non-guaranteed Disclaimer
    for match in report.matches:
        assert len(match.reasons) > 0
        assert match.official_source_url.startswith("http")
        assert match.is_verified is True
        assert ELIGIBILITY_DISCLAIMER in match.disclaimer

    # 6. Step 6: Verify Missing Information Checklist on matches
    pmfby_match = next(m for m in report.matches if "PMFBY" in m.scheme_name)
    assert len(pmfby_match.missing_information) > 0
    all_missing_text = " ".join(pmfby_match.missing_information).lower()
    assert "72" in all_missing_text or "intimation" in all_missing_text or "loss" in all_missing_text

    # 7. Step 7: Document Readiness Checklist Workflow
    # Simulate farmer marking 3 documents ready
    checked_docs = {"7/12 & 8-A Land Extract", "Aadhaar Card", "Bank Passbook / Cancelled Cheque"}
    total_docs = len(COMMON_FARMER_DOCUMENTS)
    readiness_percentage = round((len(checked_docs) / total_docs) * 100)

    assert readiness_percentage > 0
    assert readiness_percentage < 100

    # Test scheme-specific document checklist
    pmfby_docs = get_documents_for_scheme("Pradhan Mantri Fasal Bima Yojana (PMFBY)")
    assert len(pmfby_docs) >= 3
    assert any("7/12" in doc["document_name"] for doc in pmfby_docs)

    # 8. Step 8: RAG Assistant Query Response
    answer_text, sources = generate_answer("What is the 72-hour crop loss intimation deadline under PMFBY?")
    assert isinstance(answer_text, str)
    assert len(answer_text) > 0
    assert len(sources) > 0
    assert any("PMFBY" in s[0] or "Fasal Bima" in s[0] for s in sources)



def test_full_farmer_journey_no_match_scenario():
    """
    Simulates a farmer profile where no matching scheme exists.
    Must return clear, actionable next steps and helpline contacts.
    """
    report = match_farmer_to_schemes(
        district="Mumbai City",
        crops=["Rabi: Wheat"],
        assistance_type="Non-Existent Disaster Relief",
        insurance_status="No",
        farmer_problem="Non-agricultural emergency",
        verified_only=True,
    )

    assert report.has_matches is False
    assert report.total_matches == 0
    assert report.no_match_explanation is not None
    assert len(report.suggested_next_steps) >= 3
    steps_text = " ".join(report.suggested_next_steps)
    assert "1800-180-1551" in steps_text or "Kisan Call Center" in steps_text or "Talathi" in steps_text



def test_migration_safety_dry_run():
    """
    Verifies that the migration module safely reports missing PostgreSQL connection
    without altering source SQLite data.
    """
    res = migrate_to_postgres(pg_dsn="postgresql://invalid_user:invalid_pass@localhost:9999/invalid_db")
    assert res["success"] is False
    assert "Failed to connect" in res["error"] or "could not connect" in res["error"].lower()
