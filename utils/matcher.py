"""
matcher.py — Beginner-Friendly Rule-Based Scheme Matching Engine.

Phase 3 & 6/7 Module:
  Transparent, explainable matching rules supporting:
  - Six Maharashtra Drought Relief Categories
  - Location Evaluation (District & Taluka level)
  - Crop Scope Evaluation
  - Relief Need & Distress Type
  - Active vs Expired Status
  - Mandatory and Missing Information Detection
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple

from data.database import init_db, fetch_all_schemes_with_details


ELIGIBILITY_DISCLAIMER = (
    "⚠️ IMPORTANT: This matching indicates potential relevance only and does NOT "
    "guarantee official eligibility or financial sanction. Final eligibility is "
    "determined solely by competent government authorities (Talathi, Agriculture Officer, "
    "or lending bank) upon formal verification of original records and field survey reports."
)


@dataclass
class SchemeMatch:
    """
    Represents the transparent matching result for a single scheme.
    """
    scheme_id: int
    scheme_name: str
    launched_by: str
    match_status: str                   # "Potentially Relevant" or "Conditional Match"
    category: str                       # One of 6 Relief Categories or General
    source_type: str                    # Government Resolution, Circular, Portal
    eligible_talukas: str               # All or specific talukas
    effective_period: str               # Active period
    is_expired: bool                    # Active vs Expired
    reasons: List[str]                  # Transparent explanations for the match
    missing_information: List[str]      # Specific facts or documents to verify
    official_source_url: str
    verification_source: str
    is_verified: bool
    last_verified_date: Optional[str]
    disclaimer: str = ELIGIBILITY_DISCLAIMER
    scheme_details: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MatchingReport:
    """
    Complete report containing matches, summary statistics, and feedback.
    ranked_matches is the same list sorted: verified first, non-expired first,
    then by number of matching reasons. Primary recommendation = ranked_matches[0].
    """
    farmer_profile: Dict[str, Any]
    matches: List[SchemeMatch]
    total_matches: int
    verified_matches_count: int
    sample_matches_count: int
    has_matches: bool
    no_match_explanation: Optional[str] = None
    suggested_next_steps: List[str] = field(default_factory=list)
    ranked_matches: List["SchemeMatch"] = field(default_factory=list)


def evaluate_location_match(
    district: str,
    scheme_districts: str,
    taluka: Optional[str] = None,
    scheme_talukas: str = "All",
) -> Tuple[bool, str]:
    """
    Checks if the farmer's district and taluka match the scheme's eligible location.
    """
    if not district or district == "-- Select --":
        return False, "District not specified."

    district_short = district.split(" (")[0].strip().lower()
    scheme_districts_clean = scheme_districts.strip().lower()

    # 1. District matching
    district_matched = False
    if scheme_districts_clean == "all":
        district_matched = True
        loc_reason = f"Location Match: Applicable across all districts of Maharashtra, including {district}."
    else:
        districts_in_scheme = [d.strip().lower() for d in scheme_districts.split(";")]
        if any(district_short in d or d in district_short for d in districts_in_scheme):
            district_matched = True
            loc_reason = f"Location Match: Your district ({district}) is specifically notified for this scheme."
        else:
            return False, f"Location Excluded: Scheme is restricted to specific districts not including {district}."

    if not district_matched:
        return False, f"District {district} not covered."

    # 2. Taluka matching (if specific talukas defined and farmer specified taluka)
    scheme_talukas_clean = scheme_talukas.strip().lower() if scheme_talukas else "all"
    if scheme_talukas_clean != "all" and taluka and taluka != "All Talukas":
        taluka_clean = taluka.strip().lower()
        if taluka_clean in scheme_talukas_clean or "all" in scheme_talukas_clean:
            loc_reason += f" (Taluka: {taluka} matches eligible area)."
        elif any(w in scheme_talukas_clean for w in ["declared", "scarcity", "village", "notified", "drought"]):
            loc_reason += f" (Subject to your taluka/village '{taluka}' being gazetted in the active drought notice)."
        else:
            # Scheme lists specific talukas
            talukas_list = [t.strip().lower() for t in scheme_talukas.split(";")]
            if not any(taluka_clean in t for t in talukas_list):
                return False, f"Taluka Excluded: Scheme restricted to specific talukas not including {taluka}."

    return True, loc_reason



def evaluate_crop_match(farmer_crops: List[str], scheme_crops: str) -> Tuple[bool, List[str], str]:
    """
    Checks if any of the farmer's crops are covered by the scheme.
    """
    if not farmer_crops:
        return False, [], "No crops selected."

    scheme_crops_clean = scheme_crops.strip().lower()

    if scheme_crops_clean == "all":
        return True, farmer_crops, "Crop Match: Scheme applies to all agricultural crops."

    matching = []
    for c in farmer_crops:
        c_clean = c.strip().lower()
        c_name = c_clean.split(": ")[-1] if ": " in c_clean else c_clean
        if c_name in scheme_crops_clean:
            matching.append(c)

    if matching:
        matched_str = ", ".join(matching)
        return True, matching, f"Crop Match: Covers your sown crop(s): {matched_str}."

    return False, [], "Crop Excluded: Your selected crops are not notified under this scheme."


def evaluate_problem_match(
    assistance_type: Optional[str],
    farmer_problem: Optional[str],
    scheme_assistance: str,
    scheme_category: str = "",
) -> Tuple[bool, str]:
    """
    Checks if the farmer's stated problem or relief type matches the scheme.
    """
    scheme_assistance_clean = scheme_assistance.strip().lower()
    scheme_category_clean = scheme_category.strip().lower()

    if assistance_type and assistance_type != "-- Select --":
        if assistance_type.strip().lower() == scheme_assistance_clean:
            return True, f"Relief Need Match: Directly provides '{scheme_assistance}' assistance."

    if farmer_problem and farmer_problem != "-- Select --":
        p_clean = farmer_problem.lower()
        if "insurance" in p_clean or "damage" in p_clean or "crop loss" in p_clean:
            if scheme_assistance_clean in ["crop insurance", "financial aid"] or "insurance" in scheme_category_clean:
                return True, f"Problem Alignment: Addresses crop damage / loss via {scheme_assistance}."
        elif "water" in p_clean or "drip" in p_clean or "pond" in p_clean or "tanker" in p_clean:
            if scheme_assistance_clean in ["input subsidy", "financial aid", "employment"] or "water" in scheme_category_clean:
                return True, f"Problem Alignment: Supports drought water conservation & irrigation relief."
        elif "cash" in p_clean or "income" in p_clean:
            if scheme_assistance_clean == "financial aid":
                return True, "Problem Alignment: Provides direct financial transfer support."
        elif "debt" in p_clean or "loan" in p_clean or "restructuring" in p_clean:
            if scheme_assistance_clean == "loan waiver" or "loan" in scheme_category_clean:
                return True, "Problem Alignment: Offers agricultural loan restructuring or recovery stay."
        elif "wage" in p_clean or "employment" in p_clean or "livelihood" in p_clean:
            if scheme_assistance_clean == "employment" or "mgnrega" in scheme_category_clean:
                return True, "Problem Alignment: Provides guaranteed rural wage employment."
        elif "electricity" in p_clean or "pump" in p_clean:
            if "electricity" in scheme_category_clean or "input subsidy" in scheme_assistance_clean:
                return True, "Problem Alignment: Provides agricultural power tariff relief & disconnection stay."
        elif "fodder" in p_clean or "cattle" in p_clean or "livestock" in p_clean:
            if "fodder" in scheme_category_clean or "financial aid" in scheme_assistance_clean:
                return True, "Problem Alignment: Supports livestock fodder camps and cattle protection."
        elif "fee" in p_clean or "education" in p_clean or "revenue" in p_clean:
            if "education" in scheme_category_clean or "land revenue" in scheme_category_clean:
                return True, "Problem Alignment: Provides land revenue suspension & student exam fee concessions."

    return False, "Problem did not match scheme purpose."


def extract_missing_information(
    scheme: Dict[str, Any],
    insurance_status: str,
    district: str,
    taluka: Optional[str] = None,
) -> List[str]:
    """
    Identifies specific missing facts and prerequisites for a given scheme match.
    """
    missing: List[str] = []
    scheme_name = scheme.get("scheme_name", "")
    category = scheme.get("category", "")

    # 1. Insurance-related missing information
    if scheme.get("insurance_required") or "PMFBY" in scheme_name:
        if insurance_status == "Not Sure":
            missing.append(
                "KCC Loanee Status / Insurance Verification: Verify with your bank whether crop insurance premium "
                "was deducted from your KCC crop loan account for the current season."
            )
        elif insurance_status == "No":
            missing.append(
                "PMFBY Enrolment Cut-Off: If currently uninsured, check the seasonal enrolment cut-off date "
                "on pmfby.gov.in or at your nearest CSC Center."
            )
        missing.append(
            "72-Hour Claim Window: For localized crop loss, ensure mandatory intimation is lodged within 72 hours."
        )


    # 2. Scheme-specific condition missing information
    if "PoCRA" in scheme_name:
        missing.append(
            "Village Gazette Notification: Confirm if your specific village is listed in the 5,142 notified "
            "climate-vulnerable villages on mahapocra.gov.in."
        )
        missing.append(
            "Landholding Classification: Confirm small/marginal farmer status (landholding up to 2 hectares)."
        )

    elif "PM-KISAN" in scheme_name:
        missing.append(
            "e-KYC Status: Confirm if biometric / OTP-based e-KYC is completed on pmkisan.gov.in."
        )
        missing.append(
            "Exclusion Declaration: Confirm that no family member is an income tax payer or government employee."
        )

    elif "NDRF" in scheme_name or "SDRF" in scheme_name or "Drought Input Subsidy" in scheme_name:
        missing.append(
            "Taluka Drought Notification: Confirm if your taluka is officially declared drought-affected in the State GR."
        )
        missing.append(
            "Crop Loss Survey (Panchnama): Confirm if your farm suffered >33% loss verified by the joint Talathi panchnama."
        )

    elif "Electricity" in category or "Baliraja" in scheme_name:
        missing.append(
            "MSEDCL Consumer ID: Keep your 12-digit agricultural electricity consumer number ready."
        )
        missing.append(
            "Pump Rating: Confirm agricultural pump capacity (up to 7.5 HP) energized in your name."
        )

    elif "Loan Restructuring" in category or "Moratorium" in scheme_name:
        missing.append(
            "Bank Branch Application: Submit a written request to your lending branch for loan conversion."
        )

    elif "Fodder" in category or "Cattle" in scheme_name:
        missing.append(
            "Bharat Pashudhan Registration: Ensure cattle are fitted with 12-digit INAPH ear-tags."
        )

    elif "MGNREGA" in category or "EGS" in scheme_name:
        missing.append(
            "Active Job Card: Ensure household holds an active Gram Panchayat MGNREGA job card."
        )

    # 3. Mandatory document availability check
    docs = scheme.get("documents", [])
    mandatory_doc_names = [d["document_name"] for d in docs if d.get("is_mandatory")]
    if mandatory_doc_names:
        missing.append(
            f"Mandatory Documents to verify: Ensure you hold updated physical copies of: {', '.join(mandatory_doc_names[:3])}."
        )

    return missing


def match_farmer_to_schemes(
    district: str,
    crops: List[str],
    assistance_type: Optional[str] = None,
    insurance_status: str = "Not Sure",
    farmer_problem: Optional[str] = None,
    taluka: Optional[str] = None,
    category_filter: Optional[str] = None,
    verified_only: bool = True,
    include_expired: bool = False,
    db_path: Optional[str] = None,
) -> MatchingReport:
    """
    Main entry point for rule-based matching across all 6 drought relief categories.
    """
    conn = init_db(db_path)
    all_schemes = fetch_all_schemes_with_details(
        conn,
        verified_only=verified_only,
        category=category_filter,
        include_expired=include_expired,
    )
    conn.close()

    farmer_profile = {
        "district": district,
        "taluka": taluka,
        "crops": crops,
        "assistance_type": assistance_type,
        "insurance_status": insurance_status,
        "farmer_problem": farmer_problem,
        "category_filter": category_filter,
        "verified_only": verified_only,
        "include_expired": include_expired,
    }

    matched_results: List[SchemeMatch] = []

    for scheme in all_schemes:
        reasons: List[str] = []

        # 1. Location check (District and Taluka)
        loc_match, loc_reason = evaluate_location_match(
            district=district,
            scheme_districts=scheme.get("eligible_districts", ""),
            taluka=taluka,
            scheme_talukas=scheme.get("eligible_talukas", "All"),
        )
        if not loc_match:
            continue
        reasons.append(loc_reason)

        # 2. Crop check
        crop_match, matched_crops, crop_reason = evaluate_crop_match(
            crops, scheme.get("eligible_crops", "")
        )
        if not crop_match:
            continue
        reasons.append(crop_reason)

        # 3. Problem / Need / Category check
        if (assistance_type and assistance_type != "-- Select --") or (
            farmer_problem and farmer_problem != "-- Select Primary Distress / Problem --" and farmer_problem != "-- Select --"
        ):
            prob_match, prob_reason = evaluate_problem_match(
                assistance_type=assistance_type,
                farmer_problem=farmer_problem,
                scheme_assistance=scheme.get("assistance_type", ""),
                scheme_category=scheme.get("category", ""),
            )
            if not prob_match:
                continue
            reasons.append(prob_reason)

        # 4. Category filter match (if explicitly set)
        if category_filter and category_filter != "All Categories":
            if scheme.get("category", "").strip().lower() != category_filter.strip().lower():
                continue


        # 5. Missing information extraction
        missing_info = extract_missing_information(
            scheme=scheme,
            insurance_status=insurance_status,
            district=district,
            taluka=taluka,
        )

        match_status = "Potentially Relevant"
        if scheme.get("is_expired"):
            match_status = "Historical / Expired Record"
        elif not scheme.get("data_verified"):
            match_status = "Unverified Prototype Sample"

        matched_results.append(
            SchemeMatch(
                scheme_id=scheme["scheme_id"],
                scheme_name=scheme["scheme_name"],
                launched_by=scheme.get("launched_by", "Govt"),
                match_status=match_status,
                category=scheme.get("category", "General Agriculture Assistance"),
                source_type=scheme.get("source_type", "Government Resolution"),
                eligible_talukas=scheme.get("eligible_talukas", "All"),
                effective_period=scheme.get("effective_period", "Active"),
                is_expired=bool(scheme.get("is_expired", 0)),
                reasons=reasons,
                missing_information=missing_info,
                official_source_url=scheme.get("official_url", ""),
                verification_source=scheme.get("verification_source", ""),
                is_verified=bool(scheme.get("data_verified", False)),
                last_verified_date=scheme.get("last_verified_date"),
                disclaimer=ELIGIBILITY_DISCLAIMER,
                scheme_details=scheme,
            )
        )

    verified_count = sum(1 for m in matched_results if m.is_verified)
    sample_count = len(matched_results) - verified_count
    has_matches = len(matched_results) > 0

    no_match_exp = None
    next_steps: List[str] = []

    if not has_matches:
        no_match_exp = (
            f"No suitable schemes found for district '{district}' "
            f"(Taluka: '{taluka or 'All'}') and selected criteria. "
            "This may occur if the relief category requires a specific state drought GR notification."
        )
        next_steps = [
            "Contact your local Talathi, Gram Sevak, or Taluka Agriculture Officer (TAO) to check current Government Resolutions.",
            "Call the national Kisan Call Centre toll-free helpline at 1800-180-1551 (6 AM to 10 PM).",
            "Check the Government of Maharashtra official portal (https://maharashtra.gov.in) for recently gazetted drought relief circles.",
        ]
    else:
        next_steps = [
            "Review the specific 'Missing Information & Verification Checklist' for each scheme above.",
            "Obtain fresh computerized land records (7/12 extract and 8-A) from Mahabhulekh.",
            "Ensure your bank account is active and seeded with your Aadhaar for Direct Benefit Transfer (DBT).",
            "Apply only through the verified official portal link listed under each scheme.",
        ]

    return MatchingReport(
        farmer_profile=farmer_profile,
        matches=matched_results,
        ranked_matches=rank_matches(matched_results),
        total_matches=len(matched_results),
        verified_matches_count=verified_count,
        sample_matches_count=sample_count,
        has_matches=has_matches,
        no_match_explanation=no_match_exp,
        suggested_next_steps=next_steps,
    )


# ─────────────────────────────────────────────────────────────────
# PROBLEM-BASED MATCHING (Guided Questionnaire Workflow)
# ─────────────────────────────────────────────────────────────────
# This new entry point replaces the old "apply all filters at once"
# approach. The farmer's problem routes to relevant categories first,
# then location/crop filters are applied within those categories.


def _build_no_match_explanation(
    problem_index: int,
    district: str,
    taluka: Optional[str],
    insurance_status: str,
) -> str:
    """
    Builds a helpful explanation when no schemes match.
    Explains WHY a match could not be established and what information is missing.
    """
    # Import here to avoid circular dependency
    from utils.form_helpers import FARMER_PROBLEM_OPTIONS

    problem_text = FARMER_PROBLEM_OPTIONS[problem_index] if problem_index < len(FARMER_PROBLEM_OPTIONS) else "Unknown"
    parts = [
        f"**Problem reported:** {problem_text}",
        f"**Location:** {district} (Taluka: {taluka or 'All'})",
    ]

    # Explain possible reasons
    reasons = []
    if not district or district == "-- Select --":
        reasons.append("No district was selected. Many schemes are location-specific.")
    if problem_index in [0, 1] and insurance_status == "Not Sure":
        reasons.append("Insurance status is unclear — some schemes require active crop insurance.")

    # Drought-specific guidance
    if problem_index in [0, 1, 3, 6, 7]:
        reasons.append(
            "Several drought relief measures require your taluka to be officially declared "
            "drought-affected in a State Government Resolution. If no declaration has been "
            "issued yet, eligible schemes may not appear."
        )

    if reasons:
        parts.append("\n**Possible reasons:**")
        for r in reasons:
            parts.append(f"- {r}")

    return "\n".join(parts)


def _build_no_match_steps(problem_index: int) -> List[str]:
    """
    Returns practical next steps when no match is found,
    tailored to the problem type.
    """
    common_steps = [
        "Contact your local Talathi, Gram Sevak, or Taluka Agriculture Officer (TAO) for current drought notifications.",
        "Call the national Kisan Call Centre toll-free helpline: **1800-180-1551** (6 AM to 10 PM).",
        "Check the Government of Maharashtra portal (https://maharashtra.gov.in) for recent GRs.",
    ]

    # Add problem-specific helpline
    if problem_index == 2:  # Insurance
        common_steps.insert(0, "Call the PMFBY toll-free helpline: **1800-200-7710** for claim status.")
    elif problem_index == 4:  # Electricity
        common_steps.insert(0, "Call the MSEDCL toll-free helpline: **1800-212-3435** for billing or pump issues.")
    elif problem_index == 3:  # Loan
        common_steps.insert(0, "Visit your lending bank branch (commercial, RRB, or DCCB) to discuss restructuring options.")

    return common_steps


def match_by_problem(
    problem_index: int,
    district: str,
    taluka: Optional[str] = None,
    crops: Optional[List[str]] = None,
    insurance_status: str = "Not Sure",
    followup_answers: Optional[Dict[str, Any]] = None,
    verified_only: bool = True,
    include_expired: bool = False,
    db_path: Optional[str] = None,
) -> MatchingReport:
    """
    Problem-based matching entry point (replaces simultaneous filter approach).

    How it works:
      1. Uses the problem_index to determine which scheme categories are relevant.
      2. Fetches schemes from the database (same DB, no duplicates).
      3. Filters to the relevant categories (or all, for "not sure").
      4. Applies location matching (district + taluka).
      5. Applies crop matching only for crop-related problems (index 0, 1, 2).
      6. Builds a MatchingReport with transparent reasons and missing info.

    This avoids the old bug where unrelated category/assistance-type filters
    caused "No Suitable Schemes Found" even when relevant schemes existed.
    """
    # Import inside function to avoid circular dependency
    from utils.form_helpers import (
        PROBLEM_TO_CATEGORIES,
        FARMER_PROBLEM_OPTIONS,
        CROP_RELATED_PROBLEMS,
    )

    if followup_answers is None:
        followup_answers = {}

    # 1. Determine which scheme categories are relevant for this problem
    relevant_categories = PROBLEM_TO_CATEGORIES.get(problem_index)

    # 2. Fetch all schemes from the database (reuse existing DB code)
    conn = init_db(db_path)
    all_db_schemes = fetch_all_schemes_with_details(
        conn,
        verified_only=verified_only,
        include_expired=include_expired,
    )
    conn.close()

    # 3. Filter to relevant categories (None = search all)
    if relevant_categories is not None:
        category_schemes = [
            s for s in all_db_schemes
            if s.get("category", "").strip() in relevant_categories
        ]
    else:
        category_schemes = all_db_schemes

    # 4. Build farmer profile for the report
    problem_text = (
        FARMER_PROBLEM_OPTIONS[problem_index]
        if problem_index < len(FARMER_PROBLEM_OPTIONS)
        else "Unknown"
    )
    farmer_profile = {
        "problem": problem_text,
        "problem_index": problem_index,
        "district": district,
        "taluka": taluka,
        "crops": crops or [],
        "insurance_status": insurance_status,
        "followup_answers": followup_answers,
        "verified_only": verified_only,
        "include_expired": include_expired,
    }

    # 5. Decide which sub-filters to apply
    is_crop_related = problem_index in CROP_RELATED_PROBLEMS

    matched_results: List[SchemeMatch] = []

    for scheme in category_schemes:
        reasons: List[str] = []

        # ── Location check (district + taluka) ──
        if district and district != "-- Select --":
            loc_match, loc_reason = evaluate_location_match(
                district=district,
                scheme_districts=scheme.get("eligible_districts", ""),
                taluka=taluka,
                scheme_talukas=scheme.get("eligible_talukas", "All"),
            )
            if not loc_match:
                continue  # Skip schemes outside farmer's location
            reasons.append(loc_reason)

        # ── Crop check (only for crop-related problems) ──
        if is_crop_related and crops:
            crop_match, _, crop_reason = evaluate_crop_match(
                crops, scheme.get("eligible_crops", "")
            )
            if not crop_match:
                continue  # Skip schemes that don't cover farmer's crops
            reasons.append(crop_reason)

        # ── Problem relevance reason ──
        reasons.append(
            f"Problem Alignment: This measure addresses your reported issue — "
            f"'{problem_text[:80]}'"
        )

        # ── Insurance note (for crop-related problems) ──
        if problem_index in [0, 1, 2] and insurance_status == "No":
            if scheme.get("insurance_required"):
                reasons.append(
                    "⚠️ Note: This scheme requires active crop insurance. "
                    "You indicated you do not have insurance. Check conditions below."
                )

        # ── Missing information ──
        missing_info = extract_missing_information(
            scheme=scheme,
            insurance_status=insurance_status,
            district=district,
            taluka=taluka,
        )

        # Add problem-specific missing info based on follow-up answers
        if problem_index == 0:  # Drought
            if not followup_answers.get("loss_type"):
                missing_info.append(
                    "Nature of loss not specified: crop drying, reduced yield, or near-total failure."
                )
            if followup_answers.get("loss_reported") in [None, "", "Not yet"]:
                missing_info.append(
                    "Crop loss has not been reported yet. Report to your Talathi or "
                    "Agriculture Officer for the official panchnama survey."
                )
        elif problem_index == 1:  # Other crop damage
            if not followup_answers.get("damage_cause"):
                missing_info.append(
                    "Cause of crop damage not specified. Reporting requirements vary by cause."
                )
        elif problem_index == 3:  # Loan
            if not followup_answers.get("loan_type"):
                missing_info.append(
                    "Loan type not specified: crop loan (KCC) or other agricultural loan."
                )
        elif problem_index == 4:  # Electricity
            if not followup_answers.get("electricity_issue"):
                missing_info.append(
                    "Electricity issue not specified: unpaid bill, disconnection, or concession query."
                )

        # ── Match status ──
        match_status = "Potentially Relevant"
        if scheme.get("is_expired"):
            match_status = "Historical / Expired Record"
        elif not scheme.get("data_verified"):
            match_status = "Unverified Prototype Sample"

        matched_results.append(
            SchemeMatch(
                scheme_id=scheme["scheme_id"],
                scheme_name=scheme["scheme_name"],
                launched_by=scheme.get("launched_by", "Govt"),
                match_status=match_status,
                category=scheme.get("category", "General Agriculture Assistance"),
                source_type=scheme.get("source_type", "Government Resolution"),
                eligible_talukas=scheme.get("eligible_talukas", "All"),
                effective_period=scheme.get("effective_period", "Active"),
                is_expired=bool(scheme.get("is_expired", 0)),
                reasons=reasons,
                missing_information=missing_info,
                official_source_url=scheme.get("official_url", ""),
                verification_source=scheme.get("verification_source", ""),
                is_verified=bool(scheme.get("data_verified", False)),
                last_verified_date=scheme.get("last_verified_date"),
                disclaimer=ELIGIBILITY_DISCLAIMER,
                scheme_details=scheme,
            )
        )

    # 6. Build final report
    verified_count = sum(1 for m in matched_results if m.is_verified)
    sample_count = len(matched_results) - verified_count
    has_matches = len(matched_results) > 0

    no_match_exp = None
    next_steps: List[str] = []

    if not has_matches:
        no_match_exp = _build_no_match_explanation(
            problem_index, district, taluka, insurance_status
        )
        next_steps = _build_no_match_steps(problem_index)
    else:
        next_steps = [
            "Review the **Conditions to Check** section — each measure has mandatory requirements.",
            "Gather the documents listed under **Documents to Keep Ready**.",
            "Contact your local Talathi or Agriculture Officer to confirm current applicability.",
            "Apply only through the official government portals listed under **Official Sources**.",
        ]

    ranked = rank_matches(matched_results)

    return MatchingReport(
        farmer_profile=farmer_profile,
        matches=matched_results,
        ranked_matches=ranked,
        total_matches=len(matched_results),
        verified_matches_count=verified_count,
        sample_matches_count=sample_count,
        has_matches=has_matches,
        no_match_explanation=no_match_exp,
        suggested_next_steps=next_steps,
    )


# ─────────────────────────────────────────────────────────────────
# RANKING & PROGRESSIVE ELIGIBILITY (New in Phase 7 Improvements)
# ─────────────────────────────────────────────────────────────────


def rank_matches(matches: List[SchemeMatch]) -> List[SchemeMatch]:
    """
    Sorts matched schemes so the most relevant appears first.

    Ranking priority (higher is better):
      1. Verified official schemes (data_verified=True) come before unverified samples.
      2. Active / non-expired schemes come before expired ones.
      3. Schemes with more matching reasons (more specific evidence) rank higher.

    The top item becomes the 'primary recommendation'.
    Others go into the optional 'Explore Other Assistance' section.

    Example:
        ranked = rank_matches(report.matches)
        primary = ranked[0]   # Show this by default
        others  = ranked[1:]  # Show in collapsible expander
    """
    def _score(m: SchemeMatch) -> tuple:
        # Python sorts ascending, so we negate booleans to sort True first
        verified_score   = 0 if m.is_verified  else 1   # 0 = better (verified)
        expired_score    = 0 if not m.is_expired else 1  # 0 = better (not expired)
        reasons_score    = -len(m.reasons)               # more reasons = more negative = sorts first
        return (verified_score, expired_score, reasons_score)

    return sorted(matches, key=_score)


def build_eligibility_assessment(
    match: SchemeMatch,
    followup_answers: Optional[Dict[str, Any]] = None,
) -> Dict[str, List[str]]:
    """
    For ONE scheme, classifies each eligibility condition into three groups:

    - confirmed:        The farmer's answers and verified records support this condition.
    - need_to_confirm:  Requires an unanswered question, an official GR check, or
                        confirmation from the responsible authority. Never assume satisfied.
    - possible_issue:   The farmer's explicit answer indicates this condition may NOT be met
                        (e.g. farmer said 'No insurance' for a scheme requiring insurance).

    This replaces the flat 'conditions to check' list with a progressive display
    that only shows relevant information at the right time.

    IMPORTANT:
    - Only reads conditions from `match.scheme_details` (the ONE recommended scheme).
    - Never mixes conditions from other schemes.
    - Never marks a condition as confirmed unless evidence explicitly supports it.

    Returns a dict with keys 'confirmed', 'need_to_confirm', 'possible_issue'.
    Each value is a list of human-readable strings.
    """
    if followup_answers is None:
        followup_answers = {}

    confirmed: List[str] = []
    need_to_confirm: List[str] = []
    possible_issue: List[str] = []

    scheme = match.scheme_details
    scheme_name = scheme.get("scheme_name", "")
    conditions  = scheme.get("eligibility_conditions", [])

    insurance_status = followup_answers.get("insurance_status", "Not Sure")
    loss_type        = followup_answers.get("loss_type", "")
    loss_reported    = followup_answers.get("loss_reported", "")
    claim_status     = followup_answers.get("claim_status", "")
    loan_type        = followup_answers.get("loan_type", "")

    for cond in conditions:
        cat  = cond.get("category", "")
        text = cond.get("condition_text", "")
        is_mandatory = cond.get("is_mandatory", False)

        # ── PMFBY-specific condition classification ──────────────────
        if "PMFBY" in scheme_name or "Crop Insurance" in scheme_name:
            if "72-Hour" in cat or "72" in text:
                if loss_reported == "Yes":
                    confirmed.append(f"**{cat}:** {text}")
                elif loss_reported in ["No", "Not yet"]:
                    possible_issue.append(
                        f"**{cat} — Action needed:** {text}  \n"
                        "⚠️ You indicated the loss has not been reported yet. "
                        "Report within 72 hours to preserve your claim."
                    )
                else:
                    need_to_confirm.append(f"**{cat}:** {text}")
                continue

            if "Farmer" in cat or "Enrolment" in cat:
                if insurance_status == "Yes":
                    confirmed.append(f"**{cat}:** {text}")
                elif insurance_status == "No":
                    possible_issue.append(
                        f"**{cat} — Possible issue:** {text}  \n"
                        "⚠️ You indicated you do not have crop insurance. "
                        "Check pmfby.gov.in or your bank/CSC for enrolment options."
                    )
                else:
                    need_to_confirm.append(
                        f"**{cat} — Needs confirmation:** {text}  \n"
                        "Confirm whether your KCC/crop loan includes PMFBY premium deduction."
                    )
                continue

        # ── SDRF/NDRF Input Subsidy — condition classification ──────
        if "NDRF" in scheme_name or "SDRF" in scheme_name or "Input Subsidy" in scheme_name:
            if "Drought" in cat or "Taluka" in cat:
                need_to_confirm.append(
                    f"**{cat} — Official confirmation required:** {text}  \n"
                    "Check whether your taluka is listed in the active State Government Drought GR."
                )
                continue
            if "33%" in text or "Panchnama" in cat or "Survey" in cat:
                if loss_type in ["Near-total crop failure (>75% loss)", "Reduced yield (partial loss)"]:
                    confirmed.append(
                        f"**{cat} — Likely meets threshold:** {text}  \n"
                        "Based on your reported loss type. Official panchnama survey still required."
                    )
                else:
                    need_to_confirm.append(
                        f"**{cat} — Needs verification:** {text}  \n"
                        "A joint Talathi panchnama must certify >33% crop loss."
                    )
                continue

        # ── PM-KISAN — condition classification ─────────────────────
        if "PM-KISAN" in scheme_name or "KISAN" in scheme_name:
            if "e-KYC" in cat or "KYC" in text:
                need_to_confirm.append(
                    f"**{cat} — Needs confirmation:** {text}  \n"
                    "Verify on pmkisan.gov.in or your nearest CSC."
                )
                continue
            if "Exclusion" in cat:
                need_to_confirm.append(
                    f"**{cat} — Needs confirmation:** {text}  \n"
                    "Confirm no family member is an income tax payer or government employee."
                )
                continue

        # ── PoCRA — condition classification ─────────────────────────
        if "PoCRA" in scheme_name:
            if "Village" in cat or "Gazette" in text:
                need_to_confirm.append(
                    f"**{cat} — Needs confirmation:** {text}  \n"
                    "Check if your village is listed on mahapocra.gov.in (5,142 notified villages)."
                )
                continue
            if "Landholding" in cat or "marginal" in text.lower():
                need_to_confirm.append(
                    f"**{cat} — Needs confirmation:** {text}  \n"
                    "Confirm landholding classification (small/marginal ≤2 ha) with your 7/12 extract."
                )
                continue

        # ── Loan Restructuring — condition classification ─────────────
        if "Loan" in scheme_name or "Moratorium" in scheme_name:
            if "Bank" in cat or "Application" in cat:
                need_to_confirm.append(
                    f"**{cat} — Action required:** {text}  \n"
                    "Submit a written application to your lending bank branch."
                )
                continue

        # ── Generic fallback: mandatory → need_to_confirm, else need_to_confirm ──
        # We never assume any condition is confirmed unless explicitly above
        if is_mandatory:
            need_to_confirm.append(f"**{cat} [Mandatory]:** {text}")
        else:
            need_to_confirm.append(f"**{cat} [Conditional]:** {text}")

    return {
        "confirmed": confirmed,
        "need_to_confirm": need_to_confirm,
        "possible_issue": possible_issue,
    }
