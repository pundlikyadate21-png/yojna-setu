"""
validators.py — Data validation module for DroughtSahayak AI.

This module ensures:
  1. Scheme records adhere to strict quality rules (official URLs, verified dates, categories).
  2. Farmer input from forms is verified before querying the database.
  3. Unverified and expired data is flagged appropriately.
"""

import re
from datetime import datetime
from typing import Dict, Any, List, Tuple, Optional



URL_REGEX = re.compile(
    r"^https?://"  # must start with http:// or https://
    r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|"  # domain
    r"localhost|"  # localhost...
    r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"  # ...or ip
    r"(?::\d+)?"  # optional port
    r"(?:/?|[/?]\S+)$",
    re.IGNORECASE,
)


def validate_url(url: str) -> bool:
    """Validates that the given string is a valid HTTP/HTTPS URL."""
    if not isinstance(url, str):
        return False
    return bool(URL_REGEX.match(url.strip()))


def validate_date_format(date_str: str) -> bool:
    """Validates that a date string follows YYYY-MM-DD format."""
    if not date_str or not isinstance(date_str, str):
        return False
    try:
        datetime.strptime(date_str.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_scheme_dict(scheme: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """
    Validates a single scheme dictionary before insertion into database.

    Checks:
      - Mandatory fields exist and are non-empty.
      - official_url is a valid web address.
      - If data_verified is True, last_verified_date and verification_source are required.
      - eligibility_conditions is a non-empty list of valid condition objects.
      - documents is a non-empty list of valid document objects.

    Returns:
        (is_valid: bool, errors: List[str])
    """
    errors: List[str] = []

    # Required top-level string fields
    required_str_fields = [
        "scheme_name",
        "purpose",
        "launched_by",
        "assistance_type",
        "eligible_districts",
        "eligible_crops",
        "official_url",
    ]

    for field in required_str_fields:
        val = scheme.get(field)
        if not val or not isinstance(val, str) or not val.strip():
            errors.append(f"Missing or empty required field: '{field}'")

    # URL format validation
    url = scheme.get("official_url")
    if url and not validate_url(url):
        errors.append(f"Invalid official_url: '{url}' (must start with http:// or https://)")

    # Verification flag and constraints
    is_verified = scheme.get("data_verified")
    if not isinstance(is_verified, bool):
        errors.append("Field 'data_verified' must be a boolean (True or False)")
    elif is_verified:
        # If marked as verified, MUST have verified date and official source
        v_date = scheme.get("last_verified_date")
        if not v_date or not validate_date_format(str(v_date)):
            errors.append(
                f"Verified scheme requires valid 'last_verified_date' in YYYY-MM-DD format, got '{v_date}'"
            )
        v_source = scheme.get("verification_source")
        if not v_source or not isinstance(v_source, str) or not v_source.strip():
            errors.append("Verified scheme requires non-empty 'verification_source'")

    # Validate eligibility_conditions
    conditions = scheme.get("eligibility_conditions")
    if not isinstance(conditions, list) or len(conditions) == 0:
        errors.append("Field 'eligibility_conditions' must be a non-empty list")
    else:
        for idx, cond in enumerate(conditions):
            if not isinstance(cond, dict):
                errors.append(f"Condition #{idx} must be a dictionary")
                continue
            if not cond.get("category") or not isinstance(cond["category"], str):
                errors.append(f"Condition #{idx} missing string 'category'")
            if not cond.get("condition_text") or not isinstance(cond["condition_text"], str):
                errors.append(f"Condition #{idx} missing string 'condition_text'")
            if not isinstance(cond.get("is_mandatory"), bool):
                errors.append(f"Condition #{idx} 'is_mandatory' must be boolean")

    # Validate documents
    documents = scheme.get("documents")
    if not isinstance(documents, list) or len(documents) == 0:
        errors.append("Field 'documents' must be a non-empty list")
    else:
        for idx, doc in enumerate(documents):
            if not isinstance(doc, dict):
                errors.append(f"Document #{idx} must be a dictionary")
                continue
            if not doc.get("document_name") or not isinstance(doc["document_name"], str):
                errors.append(f"Document #{idx} missing string 'document_name'")
            if not isinstance(doc.get("is_mandatory"), bool):
                errors.append(f"Document #{idx} 'is_mandatory' must be boolean")

    return (len(errors) == 0, errors)


def validate_farmer_inputs(
    district: str,
    crops: List[str],
    assistance_type: str,
    insurance_status: str,
    taluka: Optional[str] = None,
) -> Tuple[bool, List[str]]:
    """
    Validates user form inputs before executing query.

    Returns:
        (is_valid: bool, errors: List[str])
    """
    errors: List[str] = []

    if not district or district == "-- Select --":
        errors.append("Please select your district.")

    if not crops or len(crops) == 0:
        errors.append("Please select at least one crop.")

    if not assistance_type or assistance_type == "-- Select --":
        errors.append("Please select a type of assistance.")

    if not insurance_status or insurance_status not in ["Yes", "No", "Not Sure"]:
        errors.append("Please select your insurance status (Yes / No / Not Sure).")

    return (len(errors) == 0, errors)


def validate_problem_inputs(
    district: str,
    problem_index: int,
) -> Tuple[bool, List[str]]:
    """
    Validates inputs for the problem-based workflow.

    This is lighter than validate_farmer_inputs because the guided
    questionnaire only asks relevant questions. The minimum requirement
    is a valid district selection.

    Args:
        district: The selected Maharashtra district.
        problem_index: Index (0-9) of the selected problem.

    Returns:
        (is_valid, errors) tuple.
    """
    errors: List[str] = []

    if not district or district == "-- Select --":
        errors.append("Please select your district in the sidebar.")

    if not isinstance(problem_index, int) or problem_index < 0 or problem_index > 9:
        errors.append("Please select a valid problem from the list.")

    return (len(errors) == 0, errors)
