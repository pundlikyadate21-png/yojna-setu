"""
tests/test_i18n.py — Unit tests for the i18n localization module.
"""

import pytest
from utils.i18n import (
    t,
    get_current_language,
    set_language,
    get_localized_problem_option,
    get_localized_category,
    TRANSLATIONS,
    MARATHI_PROBLEM_OPTIONS,
    MARATHI_CATEGORIES,
)
from utils.form_helpers import (
    FARMER_PROBLEM_OPTIONS,
    DROUGHT_RELIEF_CATEGORIES,
)


def test_translations_coverage():
    """Verify that both English and Marathi have full key coverage."""
    en_keys = set(TRANSLATIONS["en"].keys())
    mr_keys = set(TRANSLATIONS["mr"].keys())

    # Check key parity
    missing_in_mr = en_keys - mr_keys
    assert len(missing_in_mr) == 0, f"Missing Marathi translations for keys: {missing_in_mr}"

    # Verify no empty strings
    for k, v in TRANSLATIONS["en"].items():
        assert isinstance(v, str) and len(v.strip()) > 0, f"Empty English translation for {k}"

    for k, v in TRANSLATIONS["mr"].items():
        assert isinstance(v, str) and len(v.strip()) > 0, f"Empty Marathi translation for {k}"


def test_t_function_retrieval():
    """Test string retrieval in both English and Marathi."""
    title_en = t("app_title", lang="en")
    title_mr = t("app_title", lang="mr")

    assert "Yojna Setu" in title_en
    assert "योजना सेतू" in title_mr


def test_t_fallback():
    """Test fallback when key is not found."""
    assert t("non_existent_key_xyz", default="Default Value") == "Default Value"
    assert t("non_existent_key_xyz") == "non_existent_key_xyz"


def test_ten_problem_options_translated():
    """Verify that all 10 problem options have natural Marathi counterparts."""
    assert len(MARATHI_PROBLEM_OPTIONS) == 10
    assert len(FARMER_PROBLEM_OPTIONS) == 10

    for i in range(10):
        opt_en = get_localized_problem_option(i, lang="en")
        opt_mr = get_localized_problem_option(i, lang="mr")
        assert len(opt_en) > 0
        assert len(opt_mr) > 0
        assert opt_en != opt_mr


def test_six_categories_translated():
    """Verify that all 6 official drought relief categories have Marathi translations."""
    assert len(DROUGHT_RELIEF_CATEGORIES) == 6

    for cat in DROUGHT_RELIEF_CATEGORIES:
        assert cat in MARATHI_CATEGORIES, f"Category '{cat}' missing Marathi translation"
        cat_mr = get_localized_category(cat, lang="mr")
        assert len(cat_mr) > 0
        assert cat_mr != cat


def test_ten_problem_cards_structure():
    """Verify that all 10 problem cards have complete metadata in English and Marathi."""
    from utils.i18n import get_problem_cards, PROBLEM_CARD_DATA

    assert len(PROBLEM_CARD_DATA) == 10
    cards_en = get_problem_cards(lang="en")
    cards_mr = get_problem_cards(lang="mr")

    assert len(cards_en) == 10
    assert len(cards_mr) == 10

    for i in range(10):
        assert cards_en[i]["id"] == i
        assert cards_mr[i]["id"] == i
        assert len(cards_en[i]["title"]) > 0
        assert len(cards_mr[i]["title"]) > 0
        assert len(cards_en[i]["desc"]) > 0
        assert len(cards_mr[i]["desc"]) > 0
        assert len(cards_en[i]["icon"]) > 0


def test_stepper_navigation_keys():
    """Verify that stepper labels and action buttons are translated in both languages."""
    keys = [
        "stepper_location", "stepper_problem", "stepper_details", "stepper_assistance",
        "btn_continue", "btn_back", "btn_start_again", "btn_edit_details",
        "step1_title", "step2_title", "step3_title", "step4_title",
    ]
    for key in keys:
        val_en = t(key, lang="en")
        val_mr = t(key, lang="mr")
        assert len(val_en) > 0, f"Missing EN translation for {key}"
        assert len(val_mr) > 0, f"Missing MR translation for {key}"
        assert val_en != val_mr, f"Translation identical for {key}"


def test_recommendation_and_action_keys():
    """Verify newly added recommendation card and action step keys."""
    keys = [
        "rec_status_verified", "rec_status_expired", "rec_status_unverified",
        "rec_help_with", "rec_your_problem", "rec_confirmed_answers",
        "rec_need_confirm", "rec_possible_issues", "rec_mandatory_tag",
        "rec_conditional_tag", "step_pmfby_1", "step_sdrf_1", "step_loan_1",
        "step_elec_1", "step_fodder_1", "step_mgnrega_1", "step_default_1",
        "summary_problem", "summary_district", "summary_taluka", "summary_crops",
        "displaying_relief_measures", "displaying_kb_records", "helpline_local_office",
    ]
    for key in keys:
        val_en = t(key, lang="en")
        val_mr = t(key, lang="mr")
        assert len(val_en) > 0, f"Missing EN translation for {key}"
        assert len(val_mr) > 0, f"Missing MR translation for {key}"
        assert val_en != val_mr, f"Translation identical for {key}"


def test_document_guidance_bilingual():
    """Verify that get_document_guidance provides localized guidance for major documents."""
    from utils.i18n import get_document_guidance

    doc_samples = ["7/12 Extract", "8-A Extract", "Aadhaar Card", "Bank Passbook", "Panchnama Report"]
    for doc in doc_samples:
        guide_en = get_document_guidance(doc, lang="en")
        guide_mr = get_document_guidance(doc, lang="mr")
        assert guide_en is not None, f"Missing EN guidance for {doc}"
        assert guide_mr is not None, f"Missing MR guidance for {doc}"
        assert guide_en != guide_mr, f"Guidance identical for {doc}"


