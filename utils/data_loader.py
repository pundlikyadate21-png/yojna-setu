"""
data_loader.py — Scheme data loading and query engine for DroughtSahayak AI.

Features:
  - Connects to normalized SQLite / PostgreSQL database.
  - Supplies structured scheme objects with full eligibility conditions,
    document checklists, drought relief categories, and taluka filtering.
  - Supports strict verified-only filtering for official recommendations.
  - Maintains automatic fallback to data/schemes.csv if database is unavailable.
"""

import os
import sqlite3
import pandas as pd
from typing import List, Dict, Any, Optional

from data.database import (
    init_db,
    get_connection,
    get_default_db_path,
    get_scheme_full_details,
    fetch_all_schemes_with_details,
)


def ensure_database_ready() -> sqlite3.Connection:
    """Ensures the database is initialized with tables and seed data."""
    return init_db()


def load_schemes(csv_path: Optional[str] = None) -> pd.DataFrame:
    """
    Loads schemes as a Pandas DataFrame.
    Prioritizes database; falls back to CSV if database is not present.
    """
    db_path = get_default_db_path()

    try:
        conn = get_connection(db_path)
        df = pd.read_sql_query(
            """
            SELECT 
                scheme_id, scheme_name, purpose as description,
                category, source_type, eligible_districts, eligible_talukas,
                eligible_crops, effective_period, is_expired, assistance_type,
                CASE WHEN insurance_required = 1 THEN 'Yes' ELSE 'No' END as insurance_required,
                official_url as official_link,
                data_verified, last_verified_date, verification_source
            FROM schemes
            ORDER BY data_verified DESC, is_expired ASC, scheme_name ASC;
            """,
            conn,
        )
        conn.close()
        if not df.empty:
            return df
    except Exception:
        # Fall back to CSV
        pass

    # CSV fallback
    if csv_path is None:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        csv_path = os.path.join(base_dir, "data", "schemes.csv")

    return pd.read_csv(csv_path)


def filter_schemes(
    df: pd.DataFrame,
    district: Optional[str] = None,
    crop: Optional[str] = None,
    assistance_type: Optional[str] = None,
    category: Optional[str] = None,
    has_insurance: Optional[str] = None,
    verified_only: bool = False,
    active_only: bool = True,
) -> pd.DataFrame:
    """
    Filters DataFrame schemes based on farmer criteria and category.
    """
    filtered = df.copy()

    if verified_only and "data_verified" in filtered.columns:
        filtered = filtered[filtered["data_verified"] == 1]

    if active_only and "is_expired" in filtered.columns:
        filtered = filtered[filtered["is_expired"] == 0]

    if category and category != "All Categories" and "category" in filtered.columns:
        filtered = filtered[
            filtered["category"].astype(str).str.strip().str.lower()
            == category.strip().lower()
        ]

    if district:
        district_short = district.split(" (")[0]
        filtered = filtered[
            filtered["eligible_districts"].str.contains(district_short, case=False, na=False)
            | filtered["eligible_districts"].str.strip().str.lower().eq("all")
        ]

    if crop:
        filtered = filtered[
            filtered["eligible_crops"].str.contains(crop, case=False, na=False)
            | filtered["eligible_crops"].str.strip().str.lower().eq("all")
        ]

    if assistance_type and assistance_type != "-- Select --":
        filtered = filtered[
            filtered["assistance_type"].str.strip().str.lower()
            == assistance_type.strip().lower()
        ]

    if has_insurance == "No" and "insurance_required" in filtered.columns:
        filtered = filtered[
            filtered["insurance_required"].astype(str).str.strip().str.lower() != "yes"
        ]

    return filtered


def get_structured_schemes(
    district: Optional[str] = None,
    taluka: Optional[str] = None,
    crops: Optional[List[str]] = None,
    assistance_type: Optional[str] = None,
    category: Optional[str] = None,
    has_insurance: Optional[str] = None,
    verified_only: bool = False,
    include_expired: bool = False,
    db_path: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """
    Main query function for structured scheme objects:
    Fetches full scheme entities including nested conditions and documents.
    """
    conn = init_db(db_path)
    all_schemes = fetch_all_schemes_with_details(
        conn,
        verified_only=verified_only,
        category=category,
        include_expired=include_expired,
    )
    conn.close()

    matched: List[Dict[str, Any]] = []
    district_short = district.split(" (")[0].strip() if district else None
    crops_list = crops if crops else []

    for scheme in all_schemes:
        # 1. District filter
        if district_short:
            scheme_districts = scheme.get("eligible_districts", "")
            is_all_districts = scheme_districts.strip().lower() == "all"
            if not is_all_districts and district_short.lower() not in scheme_districts.lower():
                continue

        # 2. Taluka filter
        if taluka and taluka != "All Talukas":
            scheme_talukas = scheme.get("eligible_talukas", "All").strip().lower()
            if scheme_talukas != "all":
                if taluka.lower() not in scheme_talukas and "declared" not in scheme_talukas:
                    continue

        # 3. Crop filter
        if crops_list:
            scheme_crops = scheme.get("eligible_crops", "")
            is_all_crops = scheme_crops.strip().lower() == "all"
            if not is_all_crops:
                crop_match = any(c.lower() in scheme_crops.lower() for c in crops_list)
                if not crop_match:
                    continue

        # 4. Assistance type filter
        if assistance_type and assistance_type != "-- Select --":
            if scheme.get("assistance_type", "").strip().lower() != assistance_type.strip().lower():
                continue

        # 5. Category filter
        if category and category != "All Categories":
            if scheme.get("category", "").strip().lower() != category.strip().lower():
                continue

        # 6. Insurance filter
        if has_insurance == "No" and scheme.get("insurance_required"):
            continue

        matched.append(scheme)

    return matched
