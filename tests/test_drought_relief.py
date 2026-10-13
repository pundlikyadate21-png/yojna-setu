"""
test_drought_relief.py — Automated Unit Tests for the Six Maharashtra Drought Relief Categories.

Tests:
  1. Coverage of all 6 official Maharashtra drought relief categories.
  2. Verified official records retrieval and schema completeness.
  3. Unverified candidate records handling with cautionary flags.
  4. Expired and historical records handling.
  5. Location-specific (District & Taluka) filtering.
  6. Category filtering through the rule-based matching engine.
"""

import pytest
from utils.form_helpers import (
    DROUGHT_RELIEF_CATEGORIES,
    get_drought_relief_categories,
    get_talukas_for_district,
)
from utils.matcher import (
    match_farmer_to_schemes,
    evaluate_location_match,
)
from utils.data_loader import (
    get_structured_schemes,
    load_schemes,
    filter_schemes,
)
from data.database import (
    init_db,
    fetch_all_schemes_with_details,
    get_scheme_full_details,
)


def test_six_drought_relief_categories_defined():
    """Verifies that all 6 required Maharashtra drought relief categories are present."""
    cats = get_drought_relief_categories()
    assert len(cats) == 6
    assert "Agricultural Loan Restructuring & Recovery Postponement" in cats
    assert "Agricultural Pump Electricity Concessions" in cats
    assert "PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief" in cats
    assert "Land Revenue & Education Concessions" in cats
    assert "MGNREGA & Water Conservation Works" in cats
    assert "Fodder & Drinking-Water Assistance" in cats


def test_verified_records_in_all_six_categories():
    """Verifies that the database contains verified official records for the relief categories."""
    conn = init_db()
    all_schemes = fetch_all_schemes_with_details(conn, verified_only=True)
    conn.close()

    categories_found = {s.get("category") for s in all_schemes if s.get("category")}
    for required_cat in DROUGHT_RELIEF_CATEGORIES:
        assert required_cat in categories_found, f"Missing verified scheme for category: {required_cat}"


def test_unverified_candidate_records_flagged():
    """Verifies that candidate records have data_verified=False and a cautionary banner."""
    conn = init_db()
    all_schemes = fetch_all_schemes_with_details(conn, verified_only=False)
    conn.close()

    unverified = [s for s in all_schemes if not s.get("data_verified")]
    assert len(unverified) > 0

    for s in unverified:
        assert s["data_verified"] is False
        assert "prototype" in s.get("verification_source", "").lower() or "illustrative" in s.get("verification_source", "").lower() or s.get("last_verified_date") is None


def test_expired_historical_records_handling():
    """Verifies that expired / historical schemes are flagged with is_expired=True."""
    conn = init_db()
    # When include_expired=False, expired records should not be returned
    active_schemes = fetch_all_schemes_with_details(conn, verified_only=False, include_expired=False)
    # When include_expired=True, expired records should be returned
    all_schemes = fetch_all_schemes_with_details(conn, verified_only=False, include_expired=True)
    conn.close()

    expired_schemes = [s for s in all_schemes if s.get("is_expired")]
    assert len(expired_schemes) > 0
    assert all(not s.get("is_expired") for s in active_schemes)


def test_location_and_taluka_specific_filtering():
    """
    Verifies that district and taluka level matching accurately identifies
    schemes applicable to drought-vulnerable talukas (e.g. PoCRA or Fodder camps).
    """
    # 1. Beed (Marathwada drought district) should match PoCRA & Fodder camps
    report_beed = match_farmer_to_schemes(
        district="Beed",
        taluka="Kaij",
        crops=["Kharif: Soybean"],
        assistance_type="Input Subsidy",
        farmer_problem="Water Scarcity & Irrigation (Need drip, sprinkler, or farm pond subsidy)",
        verified_only=True,
    )
    assert report_beed.has_matches is True
    beed_schemes = [m.scheme_name for m in report_beed.matches]
    assert any("PoCRA" in s for s in beed_schemes)

    # 2. Ratnagiri (Konkan coastal district) should NOT match PoCRA
    report_ratnagiri = match_farmer_to_schemes(
        district="Ratnagiri",
        taluka="Ratnagiri",
        crops=["Kharif: Rice"],
        assistance_type="Input Subsidy",
        farmer_problem="Water Scarcity & Irrigation",
        category_filter="MGNREGA & Water Conservation Works",
        verified_only=True,
    )
    ratnagiri_schemes = [m.scheme_name for m in report_ratnagiri.matches]
    assert not any("PoCRA" in s for s in ratnagiri_schemes)


def test_taluka_dropdown_helper():
    """Verifies that talukas are correctly retrieved for various districts."""
    osmanabad_talukas = get_talukas_for_district("Osmanabad (Dharashiv)")
    assert "All Talukas" in osmanabad_talukas
    assert "Tuljapur" in osmanabad_talukas
    assert "Kalamb" in osmanabad_talukas

    pune_talukas = get_talukas_for_district("Pune")
    assert "Baramati" in pune_talukas
    assert "Indapur" in pune_talukas


def test_category_filtered_matching():
    """Verifies that matching can be targeted strictly to a specific relief category."""
    report = match_farmer_to_schemes(
        district="Ahmednagar",
        crops=["Kharif: Cotton"],
        assistance_type="Input Subsidy",
        category_filter="Agricultural Pump Electricity Concessions",
        verified_only=True,
    )
    assert report.has_matches is True
    for match in report.matches:
        assert match.category == "Agricultural Pump Electricity Concessions"
        assert "mahadiscom.in" in match.official_source_url or "maharashtra.gov.in" in match.official_source_url
