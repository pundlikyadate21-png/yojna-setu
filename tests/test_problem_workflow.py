"""
test_problem_workflow.py — Tests for the guided problem-based matching workflow.

Covers:
  1. Drought crop loss with insurance
  2. Drought crop loss without insurance
  3. Pending / rejected insurance claim
  4. Agricultural loan repayment difficulty
  5. Drinking water need
  6. Fodder / livestock need
  7. Missing location
  8. Location-specific scheme (PoCRA notified villages)
  9. Unverified / expired scheme filtering
  10. No suitable match exists
  11. Old category filters don't suppress relevant results
"""

import os
import sys
import pytest

# Ensure project root is on the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.matcher import match_by_problem, MatchingReport
from utils.validators import validate_problem_inputs
from utils.form_helpers import (
    FARMER_PROBLEM_OPTIONS,
    PROBLEM_TO_CATEGORIES,
    get_farmer_problem_options,
    get_categories_for_problem,
    is_crop_related_problem,
    is_insurance_related_problem,
)


# ── Fixture: use a fresh test database for all tests ──
@pytest.fixture(autouse=True)
def setup_test_db(tmp_path):
    """
    Creates a temporary database seeded with the standard schemes
    for each test. This avoids polluting the real database.
    """
    from data.database import init_db
    db_file = str(tmp_path / "test_workflow.db")
    init_db(db_file)
    return db_file


# ─────────────────────────────────────────────────────
# Test 1: Drought crop loss WITH insurance
# ─────────────────────────────────────────────────────
def test_drought_with_insurance(setup_test_db):
    """
    Farmer in Ahmednagar with soybean, drought crop drying, has PMFBY insurance.
    Should match: PMFBY, SDRF/NDRF input subsidy, and possibly PoCRA / income support.
    """
    report = match_by_problem(
        problem_index=0,  # Drought
        district="Ahmednagar",
        taluka="Parner",
        crops=["Kharif: Soybean"],
        insurance_status="Yes",
        followup_answers={"loss_type": "Crop drying / withering", "loss_reported": "Yes"},
        verified_only=False,
        db_path=setup_test_db,
    )

    assert isinstance(report, MatchingReport)
    assert report.has_matches, "Should find matches for drought with insurance in Ahmednagar"

    # Check that PMFBY is among the results
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("PMFBY" in name for name in scheme_names), (
        f"PMFBY should match for insured drought loss. Got: {scheme_names}"
    )

    # Check farmer profile is recorded correctly
    assert report.farmer_profile["insurance_status"] == "Yes"
    assert report.farmer_profile["problem_index"] == 0


# ─────────────────────────────────────────────────────
# Test 2: Drought crop loss WITHOUT insurance
# ─────────────────────────────────────────────────────
def test_drought_without_insurance(setup_test_db):
    """
    Farmer in Beed, no insurance. Should still match SDRF/NDRF
    (drought input subsidy) and PM-KISAN / income support.
    """
    report = match_by_problem(
        problem_index=0,
        district="Beed",
        crops=["Kharif: Cotton"],
        insurance_status="No",
        followup_answers={"loss_type": "Reduced yield (partial loss)"},
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Should find SDRF/income support matches even without insurance"

    # Should still match SDRF/NDRF for drought
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Drought" in name or "SDRF" in name or "NDRF" in name for name in scheme_names), (
        f"SDRF/NDRF should match for uninsured drought loss. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 3: Pending or rejected insurance claim
# ─────────────────────────────────────────────────────
def test_insurance_claim_pending(setup_test_db):
    """
    Farmer has insurance, claim is pending. Problem type = insurance issue.
    Should match PMFBY-related schemes.
    """
    report = match_by_problem(
        problem_index=2,  # Insurance problem
        district="Latur",
        insurance_status="Yes",
        followup_answers={"loss_reported": "Yes", "claim_status": "Filed — Pending"},
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Insurance issue should match PMFBY schemes"
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("PMFBY" in name or "Insurance" in name.lower() for name in scheme_names)


# ─────────────────────────────────────────────────────
# Test 4: Agricultural loan repayment difficulty
# ─────────────────────────────────────────────────────
def test_loan_difficulty(setup_test_db):
    """
    Farmer having difficulty repaying crop loan.
    Should match loan restructuring scheme.
    """
    report = match_by_problem(
        problem_index=3,  # Loan difficulty
        district="Solapur",
        followup_answers={
            "loan_type": "Crop loan (KCC / short-term)",
            "repayment_status": "Overdue / defaulted",
            "help_needed": "Loan restructuring (convert to medium-term)",
        },
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Loan difficulty should match restructuring scheme"
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Loan" in name or "Restructuring" in name for name in scheme_names), (
        f"Should match loan restructuring. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 5: Drinking water need
# ─────────────────────────────────────────────────────
def test_drinking_water(setup_test_db):
    """
    Farmer needs drinking water.
    Should match drinking water tanker scheme.
    """
    report = match_by_problem(
        problem_index=5,  # Drinking water
        district="Jalna",
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Drinking water problem should match tanker scheme"
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Drinking" in name or "Water" in name or "Tanker" in name for name in scheme_names), (
        f"Should match drinking water scheme. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 6: Fodder / livestock need
# ─────────────────────────────────────────────────────
def test_fodder_need(setup_test_db):
    """
    Farmer needs fodder for cattle in Ahmednagar (a district covered by fodder camps).
    Should match cattle fodder camp scheme.
    """
    report = match_by_problem(
        problem_index=6,  # Fodder
        district="Ahmednagar",
        followup_answers={"fodder_need": "Fodder for cattle"},
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Fodder need in Ahmednagar should match"
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Fodder" in name or "Cattle" in name for name in scheme_names), (
        f"Should match fodder/cattle scheme. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 7: Missing location (no district selected)
# ─────────────────────────────────────────────────────
def test_missing_location_validation():
    """
    When no district is selected, validation should fail.
    """
    is_valid, errors = validate_problem_inputs(
        district="-- Select --",
        problem_index=0,
    )

    assert not is_valid, "Should fail validation without district"
    assert any("district" in e.lower() for e in errors)


def test_missing_location_matching(setup_test_db):
    """
    When district is not provided, the matcher should still attempt
    matching (with reduced results) rather than crashing.
    """
    report = match_by_problem(
        problem_index=0,
        district="-- Select --",
        verified_only=False,
        db_path=setup_test_db,
    )
    # Should not crash; report should be valid
    assert isinstance(report, MatchingReport)


# ─────────────────────────────────────────────────────
# Test 8: Location-specific scheme (PoCRA notified villages)
# ─────────────────────────────────────────────────────
def test_location_specific_scheme(setup_test_db):
    """
    PoCRA is only available in specific districts (e.g. Aurangabad/Sambhajinagar).
    A farmer in Mumbai should NOT get PoCRA.
    A farmer in Aurangabad (Sambhajinagar) area should get it.
    """
    # Farmer in non-PoCRA district
    report_mumbai = match_by_problem(
        problem_index=7,  # Water conservation / employment
        district="Mumbai City",
        verified_only=False,
        db_path=setup_test_db,
    )

    pocra_in_mumbai = [
        m for m in report_mumbai.matches if "PoCRA" in m.scheme_name
    ]
    assert len(pocra_in_mumbai) == 0, "PoCRA should NOT match for Mumbai City"

    # Farmer in PoCRA district
    report_aurangabad = match_by_problem(
        problem_index=7,
        district="Aurangabad (Chhatrapati Sambhajinagar)",
        verified_only=False,
        db_path=setup_test_db,
    )

    pocra_in_aur = [
        m for m in report_aurangabad.matches if "PoCRA" in m.scheme_name
    ]
    assert len(pocra_in_aur) > 0, "PoCRA should match for Aurangabad"


# ─────────────────────────────────────────────────────
# Test 9: Unverified / expired scheme filtering
# ─────────────────────────────────────────────────────
def test_verified_only_excludes_samples(setup_test_db):
    """
    With verified_only=True, no unverified prototype samples should appear.
    """
    report = match_by_problem(
        problem_index=3,  # Loan
        district="Solapur",
        verified_only=True,
        include_expired=False,
        db_path=setup_test_db,
    )

    for match in report.matches:
        assert match.is_verified, (
            f"Verified-only mode should not return unverified scheme: {match.scheme_name}"
        )
        assert not match.is_expired, (
            f"Non-expired mode should not return expired scheme: {match.scheme_name}"
        )


def test_expired_included_when_enabled(setup_test_db):
    """
    With include_expired=True, expired/historical records should be included.
    """
    report = match_by_problem(
        problem_index=3,
        district="Solapur",
        verified_only=False,
        include_expired=True,
        db_path=setup_test_db,
    )

    # The historical farm loan waiver is expired and should appear
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Historical" in name or "Waiver" in name for name in scheme_names), (
        f"Expired scheme should appear when include_expired=True. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 10: No suitable match exists
# ─────────────────────────────────────────────────────
def test_no_suitable_match(setup_test_db):
    """
    When no scheme matches (e.g. specific district not covered by any scheme),
    the report should have no matches but provide helpful next steps.
    """
    # Fodder camps are NOT available in Mumbai
    report = match_by_problem(
        problem_index=6,  # Fodder
        district="Mumbai City",
        verified_only=True,
        db_path=setup_test_db,
    )

    # The cattle fodder scheme is limited to specific districts,
    # and drinking water may not match Mumbai either.
    # If no match, check we get useful guidance.
    if not report.has_matches:
        assert report.no_match_explanation is not None, "Should explain why no match"
        assert len(report.suggested_next_steps) > 0, "Should suggest next steps"


# ─────────────────────────────────────────────────────
# Test 11: Old category filters DON'T suppress results
# ─────────────────────────────────────────────────────
def test_old_category_no_suppression(setup_test_db):
    """
    In the old system, selecting 'Loan Waiver' assistance type while
    having a drought problem would suppress PMFBY results.
    
    The new match_by_problem should NOT have this issue because
    it routes by problem, not by assistance type.
    """
    # Drought problem — should get PMFBY even though we don't select
    # any assistance type or category
    report = match_by_problem(
        problem_index=0,
        district="Ahmednagar",
        crops=["Kharif: Soybean"],
        insurance_status="Yes",
        verified_only=False,
        db_path=setup_test_db,
    )

    scheme_names = [m.scheme_name for m in report.matches]
    assert any("PMFBY" in name for name in scheme_names), (
        "PMFBY should appear for drought problem without needing explicit "
        f"'Crop Insurance' assistance type selection. Got: {scheme_names}"
    )

    # Also check that SDRF/NDRF matches
    assert any("Drought" in name or "SDRF" in name for name in scheme_names), (
        f"SDRF/NDRF should also appear. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 12: Problem options and configuration
# ─────────────────────────────────────────────────────
def test_problem_options_count():
    """There should be exactly 10 problem options."""
    assert len(get_farmer_problem_options()) == 10


def test_problem_categories_mapping():
    """Each problem (0-9) should have a valid category mapping."""
    for i in range(10):
        categories = get_categories_for_problem(i)
        if i == 9:
            assert categories is None, "Problem 9 (not sure) should map to None (all)"
        else:
            assert isinstance(categories, list), f"Problem {i} should map to a list"
            assert len(categories) > 0, f"Problem {i} should have at least one category"


def test_crop_related_flags():
    """Only problems 0, 1, 2 should be crop-related."""
    for i in range(10):
        if i in [0, 1, 2]:
            assert is_crop_related_problem(i), f"Problem {i} should be crop-related"
        else:
            assert not is_crop_related_problem(i), f"Problem {i} should NOT be crop-related"


def test_insurance_related_flags():
    """Only problems 0, 1, 2 should need insurance status."""
    for i in range(10):
        if i in [0, 1, 2]:
            assert is_insurance_related_problem(i), f"Problem {i} should need insurance"
        else:
            assert not is_insurance_related_problem(i), f"Problem {i} should NOT need insurance"


# ─────────────────────────────────────────────────────
# Test 13: Electricity problem routing
# ─────────────────────────────────────────────────────
def test_electricity_problem(setup_test_db):
    """
    Electricity/pump problem should match Baliraja scheme.
    """
    report = match_by_problem(
        problem_index=4,
        district="Pune",
        followup_answers={"electricity_issue": "Unpaid electricity bill"},
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Electricity problem should find matches"
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Baliraja" in name or "Electricity" in name for name in scheme_names), (
        f"Should match electricity concession scheme. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────
# Test 14: Education / revenue problem routing
# ─────────────────────────────────────────────────────
def test_education_revenue_problem(setup_test_db):
    """
    Education/revenue problem should match the exam fee / land revenue scheme.
    """
    report = match_by_problem(
        problem_index=8,
        district="Nashik",
        followup_answers={"support_type": "Both", "beneficiary": "Dependent family member (student)"},
        verified_only=False,
        db_path=setup_test_db,
    )

    assert report.has_matches, "Education/revenue problem should find matches"
    scheme_names = [m.scheme_name for m in report.matches]
    assert any("Revenue" in name or "Exam" in name or "Education" in name for name in scheme_names), (
        f"Should match revenue/education scheme. Got: {scheme_names}"
    )


# ─────────────────────────────────────────────────────────────────────────────
# PHASE 7 TESTS — ranking, scheme-specific conditions, progressive eligibility
# ─────────────────────────────────────────────────────────────────────────────

from utils.matcher import rank_matches, build_eligibility_assessment, SchemeMatch


# ── Helper: build a minimal SchemeMatch for unit tests ──
def _make_match(
    scheme_id: int = 1,
    scheme_name: str = "Test Scheme",
    is_verified: bool = True,
    is_expired: bool = False,
    reasons_count: int = 2,
    conditions: list = None,
    documents: list = None,
) -> SchemeMatch:
    """Creates a minimal SchemeMatch for unit testing ranking and eligibility functions."""
    from utils.matcher import ELIGIBILITY_DISCLAIMER
    return SchemeMatch(
        scheme_id=scheme_id,
        scheme_name=scheme_name,
        launched_by="State",
        match_status="Potentially Relevant",
        category="PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief",
        source_type="State Government Resolution (GR)",
        eligible_talukas="All",
        effective_period="Active",
        is_expired=is_expired,
        reasons=["reason"] * reasons_count,
        missing_information=[],
        official_source_url="https://example.gov.in",
        verification_source="Test Source",
        is_verified=is_verified,
        last_verified_date="2026-01-01",
        disclaimer=ELIGIBILITY_DISCLAIMER,
        scheme_details={
            "scheme_name": scheme_name,
            "purpose": "Test purpose",
            "assistance_type": "Crop Insurance",
            "insurance_required": False,
            "eligible_districts": "All",
            "eligible_crops": "All",
            "eligibility_conditions": conditions or [],
            "documents": documents or [],
        },
    )


# ─────────────────────────────────────────────────────
# Test T1: rank_matches — verified before unverified
# ─────────────────────────────────────────────────────
def test_rank_verified_before_unverified():
    """
    Verified schemes must always rank above unverified samples,
    regardless of reason count or expiry.
    """
    unverified = _make_match(scheme_id=1, scheme_name="Unverified Sample", is_verified=False, reasons_count=5)
    verified   = _make_match(scheme_id=2, scheme_name="Verified Official",  is_verified=True,  reasons_count=1)

    ranked = rank_matches([unverified, verified])
    assert ranked[0].scheme_name == "Verified Official", (
        "Verified scheme must be ranked first regardless of reason count."
    )


# ─────────────────────────────────────────────────────
# Test T2: rank_matches — non-expired before expired
# ─────────────────────────────────────────────────────
def test_rank_active_before_expired():
    """
    Active (non-expired) schemes must rank before expired / historical records.
    """
    expired = _make_match(scheme_id=1, scheme_name="Expired Record", is_verified=True, is_expired=True)
    active  = _make_match(scheme_id=2, scheme_name="Active Scheme",  is_verified=True, is_expired=False)

    ranked = rank_matches([expired, active])
    assert ranked[0].scheme_name == "Active Scheme", (
        "Active scheme must rank before expired record."
    )


# ─────────────────────────────────────────────────────
# Test T3: rank_matches — more reasons ranks higher
# ─────────────────────────────────────────────────────
def test_rank_more_reasons_higher():
    """
    Among schemes with the same verified/expired status,
    the one with more matching reasons ranks first.
    """
    fewer = _make_match(scheme_id=1, scheme_name="Fewer Reasons", reasons_count=1)
    more  = _make_match(scheme_id=2, scheme_name="More Reasons",  reasons_count=4)

    ranked = rank_matches([fewer, more])
    assert ranked[0].scheme_name == "More Reasons", (
        "Scheme with more reasons should rank first."
    )


# ─────────────────────────────────────────────────────
# Test T4: ranked_matches populated on MatchingReport
# ─────────────────────────────────────────────────────
def test_ranked_matches_populated(setup_test_db):
    """
    match_by_problem() must populate ranked_matches on the returned report.
    The first item must be the highest-ranked (verified, active, most reasons).
    """
    report = match_by_problem(
        problem_index=0,  # Drought
        district="Beed",
        crops=["Kharif: Soybean"],
        insurance_status="Yes",
        verified_only=True,
        db_path=setup_test_db,
    )

    if report.has_matches:
        assert report.ranked_matches, "ranked_matches must not be empty when matches exist"
        assert len(report.ranked_matches) == len(report.matches), (
            "ranked_matches must contain the same number of matches as report.matches"
        )
        # First item should be verified (if any verified match exists)
        if any(m.is_verified for m in report.matches):
            assert report.ranked_matches[0].is_verified, (
                "Primary recommendation (ranked_matches[0]) must be verified if any verified match exists."
            )


# ─────────────────────────────────────────────────────
# Test T5: PMFBY conditions shown for PMFBY only
# ─────────────────────────────────────────────────────
def test_pmfby_conditions_from_pmfby_only(setup_test_db):
    """
    When the primary recommendation is PMFBY, build_eligibility_assessment()
    must only process PMFBY's own conditions. No PM-KISAN or PoCRA conditions
    should appear in the assessment.
    """
    report = match_by_problem(
        problem_index=0,  # Drought
        district="Ahmednagar",
        crops=["Kharif: Soybean"],
        insurance_status="Yes",
        verified_only=True,
        db_path=setup_test_db,
    )

    pmfby_matches = [m for m in report.matches if "PMFBY" in m.scheme_name]
    if not pmfby_matches:
        pytest.skip("No PMFBY match available in test database.")

    pmfby_match = pmfby_matches[0]
    assessment = build_eligibility_assessment(
        pmfby_match,
        followup_answers={"insurance_status": "Yes", "loss_reported": "Yes"},
    )

    all_assessment_text = (
        " ".join(assessment["confirmed"])
        + " ".join(assessment["need_to_confirm"])
        + " ".join(assessment["possible_issue"])
    )

    # PM-KISAN's e-KYC condition must NOT appear in PMFBY assessment
    assert "e-KYC" not in all_assessment_text, (
        "PM-KISAN e-KYC condition must not appear in PMFBY eligibility assessment."
    )
    # PoCRA village notification must NOT appear in PMFBY assessment
    assert "mahapocra" not in all_assessment_text.lower(), (
        "PoCRA village notification must not appear in PMFBY eligibility assessment."
    )
    # Loan restructuring conditions must NOT appear in PMFBY assessment
    assert "lending bank branch" not in all_assessment_text.lower(), (
        "Loan restructuring conditions must not appear in PMFBY eligibility assessment."
    )


# ─────────────────────────────────────────────────────
# Test T6: PM-KISAN conditions shown for PM-KISAN only
# ─────────────────────────────────────────────────────
def test_pmkisan_conditions_from_pmkisan_only(setup_test_db):
    """
    When the primary recommendation is PM-KISAN, build_eligibility_assessment()
    must only process PM-KISAN's own conditions.
    PMFBY's 72-hour intimation must NOT appear.
    """
    report = match_by_problem(
        problem_index=0,
        district="Pune",
        crops=["Kharif: Soybean"],
        insurance_status="Not Sure",
        verified_only=False,  # PM-KISAN may be in unverified data
        db_path=setup_test_db,
    )

    pmkisan_matches = [m for m in report.matches if "PM-KISAN" in m.scheme_name or "KISAN" in m.scheme_name]
    if not pmkisan_matches:
        pytest.skip("No PM-KISAN match available in test database.")

    pmkisan_match = pmkisan_matches[0]
    assessment = build_eligibility_assessment(pmkisan_match, followup_answers={"insurance_status": "Not Sure"})

    all_text = " ".join(
        assessment["confirmed"] + assessment["need_to_confirm"] + assessment["possible_issue"]
    )

    # PMFBY's 72-hour intimation must NOT appear in PM-KISAN assessment
    assert "72-Hour" not in all_text and "72 hours" not in all_text.lower(), (
        "PMFBY 72-hour intimation must not appear in PM-KISAN eligibility assessment."
    )


# ─────────────────────────────────────────────────────
# Test T7: PoCRA conditions shown for PoCRA only
# ─────────────────────────────────────────────────────
def test_pocra_conditions_from_pocra_only(setup_test_db):
    """
    When the primary recommendation is PoCRA, build_eligibility_assessment()
    must only process PoCRA's own conditions.
    PMFBY 72-hour intimation and PM-KISAN e-KYC must NOT appear.
    """
    report = match_by_problem(
        problem_index=0,
        district="Latur",
        crops=["Kharif: Soybean"],
        insurance_status="Not Sure",
        verified_only=False,
        db_path=setup_test_db,
    )

    pocra_matches = [m for m in report.matches if "PoCRA" in m.scheme_name]
    if not pocra_matches:
        pytest.skip("No PoCRA match available in test database.")

    pocra_match = pocra_matches[0]
    assessment = build_eligibility_assessment(pocra_match, followup_answers={"insurance_status": "Not Sure"})

    all_text = " ".join(
        assessment["confirmed"] + assessment["need_to_confirm"] + assessment["possible_issue"]
    )

    assert "e-KYC" not in all_text, (
        "PM-KISAN e-KYC must not appear in PoCRA eligibility assessment."
    )
    assert "72-Hour" not in all_text and "72 hours" not in all_text.lower(), (
        "PMFBY 72-hour must not appear in PoCRA eligibility assessment."
    )


# ─────────────────────────────────────────────────────
# Test T8: Progressive eligibility — confirmed when loss reported
# ─────────────────────────────────────────────────────
def test_eligibility_confirmed_when_loss_reported():
    """
    For PMFBY, when loss_reported == 'Yes', the 72-Hour condition
    must move to 'confirmed', not 'need_to_confirm'.
    """
    match = _make_match(
        scheme_name="Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        conditions=[
            {"category": "72-Hour Intimation", "condition_text": "Report within 72 hours.", "is_mandatory": True},
            {"category": "Enrolment Modality", "condition_text": "Enrolled via bank or CSC.", "is_mandatory": True},
        ],
    )

    assessment = build_eligibility_assessment(
        match,
        followup_answers={"insurance_status": "Yes", "loss_reported": "Yes"},
    )

    assert any("72-Hour" in item for item in assessment["confirmed"]), (
        "72-Hour intimation must be in 'confirmed' when loss_reported == 'Yes'."
    )
    assert not any("72-Hour" in item for item in assessment["need_to_confirm"]), (
        "72-Hour must NOT be in 'need_to_confirm' when loss_reported == 'Yes'."
    )


# ─────────────────────────────────────────────────────
# Test T9: Progressive eligibility — possible issue when no insurance
# ─────────────────────────────────────────────────────
def test_eligibility_possible_issue_when_no_insurance():
    """
    For PMFBY, when insurance_status == 'No', the Enrolment condition
    must move to 'possible_issue', not 'confirmed'.
    """
    match = _make_match(
        scheme_name="Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        conditions=[
            {"category": "Enrolment Modality", "condition_text": "Enrolled via bank or CSC.", "is_mandatory": True},
        ],
    )

    assessment = build_eligibility_assessment(
        match,
        followup_answers={"insurance_status": "No", "loss_reported": "No"},
    )

    assert any("Enrolment" in item for item in assessment["possible_issue"]), (
        "Enrolment condition must be in 'possible_issue' when farmer has no insurance."
    )
    assert not any("Enrolment" in item for item in assessment["confirmed"]), (
        "Enrolment must NOT be in 'confirmed' when farmer has no insurance."
    )


# ─────────────────────────────────────────────────────
# Test T10: Progressive eligibility — unresolved condition in need_to_confirm
# ─────────────────────────────────────────────────────
def test_eligibility_unresolved_in_need_to_confirm():
    """
    A condition for which no explicit answer is available must appear in
    'need_to_confirm', never assumed as confirmed.
    """
    match = _make_match(
        scheme_name="Maharashtra State Drought Input Subsidy (NDRF/SDRF)",
        conditions=[
            {"category": "Taluka Drought Notification", "condition_text": "Taluka must be declared drought-affected.", "is_mandatory": True},
        ],
    )

    assessment = build_eligibility_assessment(
        match,
        followup_answers={},  # No answers provided
    )

    assert any("Taluka" in item or "drought" in item.lower() for item in assessment["need_to_confirm"]), (
        "Taluka drought notification must be in 'need_to_confirm' when no answer is available."
    )
    assert not assessment["confirmed"], (
        "No condition should be in 'confirmed' when no answers are provided."
    )


# ─────────────────────────────────────────────────────
# Test T11: Multiple matches — best-supported match is primary
# ─────────────────────────────────────────────────────
def test_multiple_matches_best_is_primary(setup_test_db):
    """
    When multiple schemes match, ranked_matches[0] (primary recommendation)
    must be verified and active. The rest go to 'Explore Other Assistance'.
    """
    report = match_by_problem(
        problem_index=0,  # Drought
        district="Beed",
        crops=["Kharif: Soybean"],
        insurance_status="Yes",
        verified_only=False,
        db_path=setup_test_db,
    )

    if report.total_matches < 2:
        pytest.skip("Need at least 2 matches for this test.")

    primary = report.ranked_matches[0]
    alternatives = report.ranked_matches[1:]

    # Primary must be the best (verified > unverified, active > expired)
    for alt in alternatives:
        if not primary.is_verified and alt.is_verified:
            pytest.fail("An unverified scheme ranked above a verified scheme — ranking is wrong.")
        if primary.is_verified == alt.is_verified and not primary.is_expired and alt.is_expired:
            pass  # Active primary, expired alt — correct
        if primary.is_verified == alt.is_verified and primary.is_expired and not alt.is_expired:
            pytest.fail("An expired scheme ranked above an active scheme — ranking is wrong.")

    assert len(alternatives) == report.total_matches - 1, (
        "Alternatives count must equal total_matches minus the primary."
    )


# ─────────────────────────────────────────────────────
# Test T12: Unverified scheme excluded with verified_only=True
# ─────────────────────────────────────────────────────
def test_unverified_excluded_when_strict(setup_test_db):
    """
    With verified_only=True, unverified schemes must not appear
    in the matched results even if they match the problem category.
    """
    report = match_by_problem(
        problem_index=0,
        district="Aurangabad (Chhatrapati Sambhajinagar)",
        crops=["Kharif: Soybean"],
        insurance_status="Not Sure",
        verified_only=True,
        include_expired=False,
        db_path=setup_test_db,
    )

    for match in report.matches:
        assert match.is_verified, (
            f"Unverified scheme '{match.scheme_name}' appeared with verified_only=True."
        )


# ─────────────────────────────────────────────────────
# Test T13: Expired scheme excluded by default
# ─────────────────────────────────────────────────────
def test_expired_scheme_excluded_by_default(setup_test_db):
    """
    With include_expired=False (default), expired/historical schemes
    must not appear in results.
    """
    report = match_by_problem(
        problem_index=0,
        district="Beed",
        crops=["Kharif: Soybean"],
        insurance_status="Not Sure",
        verified_only=False,
        include_expired=False,
        db_path=setup_test_db,
    )

    for match in report.matches:
        assert not match.is_expired, (
            f"Expired scheme '{match.scheme_name}' appeared with include_expired=False."
        )


# ─────────────────────────────────────────────────────
# Test T14: No match — informative explanation, not generic message
# ─────────────────────────────────────────────────────
def test_no_match_gives_explanation(setup_test_db):
    """
    When no schemes match, the report must provide a no_match_explanation
    string that helps the farmer understand why and what to do next.
    """
    report = match_by_problem(
        problem_index=9,  # Not sure — searches all
        district="Mumbai City",  # Urban district — unlikely to have drought schemes
        crops=[],
        insurance_status="Not Sure",
        verified_only=True,
        include_expired=False,
        db_path=setup_test_db,
    )

    if report.has_matches:
        pytest.skip("Unexpected match found for this input — explanation test not applicable.")

    assert report.no_match_explanation is not None, (
        "No-match report must include an explanation string."
    )
    assert len(report.no_match_explanation) > 20, (
        "No-match explanation must be a meaningful string, not just a generic label."
    )
    assert report.suggested_next_steps, (
        "No-match report must include at least one suggested next step."
    )


# ─────────────────────────────────────────────────────
# Test T15: Old category conflict does not suppress results
# ─────────────────────────────────────────────────────
def test_problem_routing_ignores_old_category_conflict(setup_test_db):
    """
    The match_by_problem() function routes by problem_index, not old category dropdowns.
    Selecting problem_index=0 (drought) should find PMFBY-category schemes even if no
    old 'category_filter' was passed — because problem_index already routes correctly.
    This tests that the old bug (conflicting category+assistance_type suppressing results)
    does not happen in the problem-based workflow.
    """
    # Drought problem (index 0) routes to PMFBY + MGNREGA categories
    report_problem_based = match_by_problem(
        problem_index=0,
        district="Pune",
        crops=["Kharif: Soybean"],
        insurance_status="Yes",
        verified_only=True,
        db_path=setup_test_db,
    )

    # The old approach would pass category_filter="Agricultural Loan Restructuring & Recovery Postponement"
    # alongside farmer_problem="crop loss" — this caused zero results due to contradiction.
    # The new approach doesn't do this — problem_index routes to correct categories.
    # Verify: the problem-based approach finds at least as many results as an unfiltered search.
    from utils.matcher import match_farmer_to_schemes
    report_old_style_conflict = match_farmer_to_schemes(
        district="Pune",
        crops=["Kharif: Soybean"],
        assistance_type="Loan Waiver",  # Deliberately wrong for drought problem
        farmer_problem="Crop Damage or Drought Yield Loss (Need insurance claim / relief)",
        category_filter="Agricultural Loan Restructuring & Recovery Postponement",  # Conflicting
        insurance_status="Yes",
        verified_only=True,
        db_path=setup_test_db,
    )

    # The old approach with conflicting filters returns 0 or fewer matches
    # The new problem-based approach must return at least as many or more
    assert report_problem_based.total_matches >= report_old_style_conflict.total_matches, (
        "Problem-based routing must find at least as many results as old conflicting-filter approach."
    )
