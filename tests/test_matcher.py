"""
test_matcher.py — Comprehensive tests for rule-based scheme matching engine.

Tests:
  1. Successful scheme matching with verified official schemes.
  2. Missing information detection (insurance status, land records, e-KYC).
  3. No suitable result handling (transparent explanation and helpline steps).
  4. Location-based exclusion (districts outside project coverage).
  5. Crop-based matching and exclusion.
  6. Non-guarantee eligibility disclaimer presence on all matches.
"""

import pytest
from utils.matcher import (
    match_farmer_to_schemes,
    evaluate_location_match,
    evaluate_crop_match,
    evaluate_problem_match,
    ELIGIBILITY_DISCLAIMER,
)


def test_successful_matching_pmfby():
    """
    Farmer in Beed growing Kharif Soybean with Crop Insurance need.
    Must match verified PMFBY with transparent reasons and official source.
    """
    report = match_farmer_to_schemes(
        district="Beed",
        crops=["Kharif: Soybean"],
        assistance_type="Crop Insurance",
        insurance_status="Yes",
        verified_only=True,
    )

    assert report.has_matches is True
    assert report.total_matches >= 1

    matched_names = [m.scheme_name for m in report.matches]
    assert "Pradhan Mantri Fasal Bima Yojana (PMFBY)" in matched_names

    pmfby = next(m for m in report.matches if "PMFBY" in m.scheme_name)
    assert pmfby.is_verified is True
    assert pmfby.match_status == "Potentially Relevant"
    assert "https://pmfby.gov.in" in pmfby.official_source_url

    # Check that transparent reasons are provided
    assert len(pmfby.reasons) >= 2
    assert any("Location Match" in r for r in pmfby.reasons)
    assert any("Crop Match" in r for r in pmfby.reasons)

    # Check non-guarantee disclaimer
    assert ELIGIBILITY_DISCLAIMER in pmfby.disclaimer


def test_missing_information_detection():
    """
    Verify that missing information flags specific prerequisites
    based on farmer context and scheme requirements.
    """
    # 1. Test 'Not Sure' insurance status triggers KCC loan check
    report = match_farmer_to_schemes(
        district="Beed",
        crops=["Kharif: Soybean"],
        assistance_type="Crop Insurance",
        insurance_status="Not Sure",
        verified_only=True,
    )
    pmfby = next(m for m in report.matches if "PMFBY" in m.scheme_name)
    assert any("KCC Loanee Status" in item for item in pmfby.missing_information)

    # 2. Test PM-KISAN flags e-KYC and exclusion criteria
    report_pmkisan = match_farmer_to_schemes(
        district="Pune",
        crops=["Rabi: Wheat"],
        assistance_type="Financial Aid",
        verified_only=True,
    )
    pmkisan = next(m for m in report_pmkisan.matches if "PM-KISAN" in m.scheme_name)
    assert any("e-KYC" in item for item in pmkisan.missing_information)
    assert any("Exclusion Declaration" in item for item in pmkisan.missing_information)

    # 3. Test PoCRA flags landholding size (< 2 hectares)
    report_pocra = match_farmer_to_schemes(
        district="Jalna",
        crops=["Kharif: Cotton"],
        assistance_type="Input Subsidy",
        verified_only=True,
    )
    pocra = next(m for m in report_pocra.matches if "PoCRA" in m.scheme_name)
    assert any("Landholding Classification" in item for item in pocra.missing_information)


def test_no_suitable_result_handling():
    """
    When no verified schemes match, report must explain why and provide helpline advice.
    """
    report = match_farmer_to_schemes(
        district="Mumbai City",
        crops=["Rabi: Wheat"],
        assistance_type="Non-Existent Disaster Relief",
        verified_only=True,
    )

    assert report.has_matches is False
    assert report.total_matches == 0
    assert report.no_match_explanation is not None
    assert "No suitable schemes found" in report.no_match_explanation

    # Must suggest actionable steps including Kisan Call Centre
    assert len(report.suggested_next_steps) >= 3
    assert any("1800-180-1551" in step for step in report.suggested_next_steps)


def test_location_exclusion_pocra():
    """
    PoCRA is strictly for 15 climate-vulnerable districts in Marathwada/Vidarbha/Jalgaon.
    A farmer in Ratnagiri (coastal Konkan) must NOT match PoCRA.
    """
    report_ratnagiri = match_farmer_to_schemes(
        district="Ratnagiri",
        crops=["Kharif: Rice"],
        assistance_type="Input Subsidy",
        farmer_problem="Water Scarcity & Irrigation (Need drip, sprinkler, or farm pond subsidy)",
        category_filter="MGNREGA & Water Conservation Works",
        verified_only=True,
    )
    ratnagiri_schemes = [m.scheme_name for m in report_ratnagiri.matches]
    assert not any("PoCRA" in name for name in ratnagiri_schemes)

    # But a farmer in Beed (one of the 15 PoCRA districts) MUST match
    report_beed = match_farmer_to_schemes(
        district="Beed",
        crops=["Kharif: Soybean"],
        assistance_type="Input Subsidy",
        farmer_problem="Water Scarcity & Irrigation (Need drip, sprinkler, or farm pond subsidy)",
        category_filter="MGNREGA & Water Conservation Works",
        verified_only=True,
    )
    beed_schemes = [m.scheme_name for m in report_beed.matches]
    assert any("PoCRA" in name for name in beed_schemes)


def test_crop_matching_evaluation():
    """Test standalone evaluate_crop_match helper."""
    # Scheme applies to all crops
    match, crops, reason = evaluate_crop_match(["Kharif: Rice"], "All")
    assert match is True
    assert "Crop Match" in reason

    # Scheme applies to specific crops
    match, crops, reason = evaluate_crop_match(
        ["Kharif: Soybean"], "Kharif: Soybean;Kharif: Cotton"
    )
    assert match is True
    assert "Soybean" in crops[0]

    # Scheme excludes unlisted crops
    match, crops, reason = evaluate_crop_match(
        ["Rabi: Onion"], "Kharif: Soybean;Kharif: Cotton"
    )
    assert match is False
    assert "Crop Excluded" in reason


def test_no_guarantee_eligibility_claim():
    """Verify that every match explicitly refrains from claiming guaranteed eligibility."""
    report = match_farmer_to_schemes(
        district="Beed",
        crops=["Kharif: Soybean"],
        assistance_type="Financial Aid",
        verified_only=False,  # Test both verified and sample
    )

    assert report.has_matches is True
    for match in report.matches:
        # Status must never say "Guaranteed" or "Eligible"
        assert "Guaranteed" not in match.match_status
        assert match.match_status in [
            "Potentially Relevant",
            "Unverified Prototype Sample",
            "Historical / Expired Record",
        ]
        # Must include the statutory non-guarantee disclaimer
        assert "does NOT guarantee official eligibility" in match.disclaimer

