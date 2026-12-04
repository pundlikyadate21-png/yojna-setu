"""
app.py — Yojna Setu AI: Modernized UI & Guided Step-by-Step Farmer Assistance Workflow.

Features:
  - Modern Agricultural Theme: Natural greens, cream backgrounds, and earthy harvest accents.
  - Bilingual Localization: English and Marathi (मराठी) support with persistent session state.
  - Guided 4-Step Questionnaire:
      * Step 1: Location (District & Taluka with validation)
      * Step 2: Farmer's Problem (10 large clickable visual cards with icons & descriptions)
      * Step 3: Follow-up Questions (Tailored specifically to the chosen distress)
      * Step 4: Potentially Relevant Assistance (Explainable matching results)
  - Full Navigation: Continue, Back, and Start Again with answer preservation and revalidation.
  - Dual SQLite & PostgreSQL Database Architecture
  - Grounded RAG Assistant (Groq LLM + ChromaDB)
  - Interactive Document Readiness Checklist & Multimodal AI Inspector
"""

import os
import streamlit as st
import pandas as pd
from typing import List, Dict
from dotenv import load_dotenv

# Load environment configuration (.env)
load_dotenv()

from utils.i18n import (
    t,
    get_current_language,
    set_language,
    get_localized_problem_option,
    get_localized_category,
    get_problem_cards,
    get_document_guidance,
    SUPPORTED_LANGUAGES,
)
from utils.geo_and_scheme_i18n import (
    get_localized_district,
    get_localized_taluka,
    get_localized_scheme_name,
    get_localized_scheme_purpose,
    get_localized_condition_category,
    get_localized_condition_text,
    get_localized_document_name,
    get_localized_document_desc,
)
from utils.form_helpers import (
    get_district_list,
    get_talukas_for_district,
    get_crop_list,
    get_insurance_status_options,
    get_drought_relief_categories,
    get_farmer_problem_options,
    is_crop_related_problem,
    is_insurance_related_problem,
    DROUGHT_RELIEF_CATEGORIES,
    FARMER_PROBLEM_OPTIONS,
)
from utils.validators import validate_farmer_inputs, validate_problem_inputs
from utils.data_loader import (
    load_schemes,
    filter_schemes,
    get_structured_schemes,
    ensure_database_ready,
)
from utils.matcher import (
    match_farmer_to_schemes,
    match_by_problem,
    rank_matches,
    build_eligibility_assessment,
    MatchingReport,
    SchemeMatch,
    ELIGIBILITY_DISCLAIMER,
)

# ──────────────────────────────────────────────
# 1. PAGE SETUP & DATABASE INITIALIZATION
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Yojna Setu AI — Maharashtra Farmer Relief",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize language in session state (default: Marathi 'mr' for authentic local farmer experience)
if "selected_lang_code" not in st.session_state:
    st.session_state["selected_lang_code"] = "mr"

current_lang = get_current_language()

# Initialize Wizard State
if "wizard_step" not in st.session_state:
    st.session_state["wizard_step"] = 0

# Function to render the stepper navigation bar
def render_stepper(current_step: int):
    """Render a visual stepper indicating progress through the wizard steps."""
    steps = ["Welcome", "Problem", "Farm Details", "Matches", "Scheme Details"]
    cols = st.columns(len(steps))
    for idx, (col, label) in enumerate(zip(cols, steps), start=1):
        with col:
            if idx == current_step:
                st.markdown(f"<div class='step-node active'><div class='step-circle'>{idx}</div>{label}</div>", unsafe_allow_html=True)
            elif idx < current_step:
                st.markdown(f"<div class='step-node completed'><div class='step-circle'>{idx}</div>{label}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='step-node'><div class='step-circle'>{idx}</div>{label}</div>", unsafe_allow_html=True)

# Welcome Screen (Step 0)
if st.session_state["wizard_step"] == 0:
    import base64 as _b64
    _hero_path = os.path.join(os.path.dirname(__file__), "assets", "farmer_hero.jpg")
    _hero_b64 = ""
    if os.path.exists(_hero_path):
        with open(_hero_path, "rb") as _img_f:
            _hero_b64 = _b64.b64encode(_img_f.read()).decode()

    _lang = get_current_language()
    if _lang == "mr":
        _kicker = "तुमची शेती. तुमचे पुढचे पाउल."
        _title  = "तुमच्या शेतीसाठी मदत शोधा."
        _desc   = "आम्ही तुमच्या शेतीची समस्या समजून घेउ आणि तुम्हाला सरकारी योजनांची माहिती देउ."
        _cta      = "🌾 सुरू करा"
        _type_l   = "⌨️ समस्या लिहा"
        _choose_l = "🔲 समस्या निवडा"
        _steps_t  = "सोपी पद्धत, तुमच्या गतीने"
        _s1 = "तुमची समस्या सांगा"
        _s2 = "शेतीची माहिती द्या"
        _s3 = "योजना पहा"
    else:
        _kicker   = "YOUR FARM. YOUR NEXT STEP."
        _title    = "Find support for your farm."
        _desc     = "Tell us about your farm problem. This guide helps you explore government schemes that may be relevant."
        _cta      = "🌾 Get Started"
        _type_l   = "⌨️ Type a problem"
        _choose_l = "🔲 Choose a problem"
        _steps_t  = "Simple steps, at your pace"
        _s1 = "Tell us your problem"
        _s2 = "Share farm details"
        _s3 = "See possible schemes"

    _hero_html = ""
    if _hero_b64:
        _hero_html = f"<img src='data:image/jpeg;base64,{_hero_b64}' style='width:100%;max-width:680px;height:auto;border-radius:16px;margin:0 auto 1.5rem;display:block;animation:gentleFloat 5s ease-in-out infinite;filter:drop-shadow(0 12px 36px rgba(0,0,0,0.40));' alt='Farmer in field'/>"

    st.markdown(f"""
    <div style="max-width:720px;margin:0 auto;background:rgba(255,255,255,0.06);backdrop-filter:blur(24px) saturate(160%);-webkit-backdrop-filter:blur(24px);border:1px solid rgba(134,239,172,0.20);border-radius:28px;padding:2.5rem 2rem;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,0.38),inset 0 1px 0 rgba(255,255,255,0.12);position:relative;overflow:hidden;animation:welcomeFloat 0.9s cubic-bezier(0.16,1,0.3,1) both;">
        <!-- animated shimmer top border -->
        <div style="position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,rgba(134,239,172,0.65),rgba(251,191,36,0.50),rgba(56,189,248,0.40),transparent);border-radius:28px 28px 0 0;background-size:200% 100%;animation:shimmerSweep 3s linear infinite;"></div>
        <!-- floating particle dots -->
        <div style="position:absolute;top:12%;left:8%;width:6px;height:6px;background:rgba(134,239,172,0.35);border-radius:50%;animation:floatParticle 5.2s ease-in-out infinite;"></div>
        <div style="position:absolute;top:25%;right:10%;width:4px;height:4px;background:rgba(251,191,36,0.28);border-radius:50%;animation:floatParticle 7s ease-in-out 1.5s infinite;"></div>
        <div style="position:absolute;bottom:18%;left:15%;width:5px;height:5px;background:rgba(56,189,248,0.22);border-radius:50%;animation:floatParticle 6.3s ease-in-out 0.8s infinite;"></div>
        <div style="position:absolute;bottom:30%;right:8%;width:3px;height:3px;background:rgba(134,239,172,0.25);border-radius:50%;animation:floatParticle 8s ease-in-out 2.2s infinite;"></div>
        <div style="margin-bottom:1.2rem;">
            <span style="font-size:1.7rem;font-weight:700;color:#86efac;font-family:Outfit,sans-serif;text-shadow:0 0 28px rgba(134,239,172,0.35);animation:valueGlow 3s ease-in-out infinite;display:inline-block;">🌱 YOJNA SETU</span>
        </div>
        {_hero_html}
        <p style="font-size:0.8rem;font-weight:600;color:rgba(134,239,172,0.65);letter-spacing:2px;text-transform:uppercase;margin-bottom:0.25rem;">{_kicker}</p>
        <h1 style="font-size:1.8rem;font-weight:700;color:#ffffff;margin:0.25rem 0 0.75rem;font-family:Outfit,sans-serif;text-shadow:0 2px 16px rgba(0,0,0,0.30);">{_title}</h1>
        <p style="font-size:1rem;color:rgba(209,250,229,0.82);line-height:1.65;margin-bottom:1.5rem;">{_desc}</p>
        <div style="display:flex;gap:12px;justify-content:center;margin-bottom:2rem;flex-wrap:wrap;">
            <div style="background:rgba(255,255,255,0.07);backdrop-filter:blur(12px);border:1px solid rgba(134,239,172,0.22);border-radius:14px;padding:12px 20px;font-size:0.95rem;color:rgba(209,250,229,0.90);font-weight:500;transition:all 0.3s ease;">{_type_l}</div>
            <div style="background:rgba(255,255,255,0.07);backdrop-filter:blur(12px);border:1px solid rgba(134,239,172,0.22);border-radius:14px;padding:12px 20px;font-size:0.95rem;color:rgba(209,250,229,0.90);font-weight:500;transition:all 0.3s ease;">{_choose_l}</div>
        </div>
        <div style="text-align:left;background:rgba(34,197,94,0.07);backdrop-filter:blur(10px);border:1px solid rgba(134,239,172,0.18);border-radius:16px;padding:16px 20px;margin-top:1rem;">
            <p style="font-weight:700;color:#86efac;font-size:0.95rem;margin-bottom:10px;letter-spacing:0.3px;">{_steps_t}</p>
            <p style="font-size:0.88rem;color:rgba(209,250,229,0.80);margin:6px 0;">1. {_s1}</p>
            <p style="font-size:0.88rem;color:rgba(209,250,229,0.80);margin:6px 0;">2. {_s2}</p>
            <p style="font-size:0.88rem;color:rgba(209,250,229,0.80);margin:6px 0;">3. {_s3}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


    st.write("")
    _col_start = st.columns([1, 2, 1])
    with _col_start[1]:
        if st.button(_cta, key="start_wizard", use_container_width=True, type="primary"):
            st.session_state["wizard_step"] = 1
            st.rerun()
    st.stop()

# Render the stepper at top of each subsequent page
if st.session_state["wizard_step"] > 0:
    render_stepper(st.session_state["wizard_step"])

if "farmer_district" not in st.session_state:
    st.session_state["farmer_district"] = "-- Select --"

if "farmer_taluka" not in st.session_state:
    st.session_state["farmer_taluka"] = "All Talukas"

if "selected_problem_idx" not in st.session_state:
    st.session_state["selected_problem_idx"] = 0

if "previous_problem_idx" not in st.session_state:
    st.session_state["previous_problem_idx"] = 0

if "matching_report" not in st.session_state:
    st.session_state["matching_report"] = None

# Ensure database is created and seeded
ensure_database_ready()


def handle_problem_change(new_idx: int):
    """Clears or revalidates incompatible follow-up answers when problem changes."""
    prev_idx = st.session_state.get("previous_problem_idx")
    if prev_idx != new_idx:
        keys_to_clear = [
            "drought_crops", "drought_season", "drought_loss_type", "drought_insurance", "drought_reported", "drought_claim",
            "damage_cause", "damage_date", "damage_crops", "damage_insurance", "damage_claim",
            "ins_status", "ins_reported", "ins_claim",
            "loan_type", "repayment_status", "loan_help",
            "elec_issue",
            "water_need",
            "fodder_need",
            "work_type",
            "support_type", "beneficiary",
        ]
        for k in keys_to_clear:
            if k in st.session_state:
                del st.session_state[k]
        st.session_state["previous_problem_idx"] = new_idx
    st.session_state["selected_problem_idx"] = new_idx


def reset_questionnaire():
    """Resets the questionnaire to Step 1 and clears state."""
    st.session_state["wizard_step"] = 1
    st.session_state["farmer_district"] = "-- Select --"
    st.session_state["farmer_taluka"] = "All Talukas"
    st.session_state["selected_problem_idx"] = 0
    st.session_state["previous_problem_idx"] = 0
    st.session_state["matching_report"] = None
    keys_to_clear = [
        "drought_crops", "drought_season", "drought_loss_type", "drought_insurance", "drought_reported", "drought_claim",
        "damage_cause", "damage_date", "damage_crops", "damage_insurance", "damage_claim",
        "ins_status", "ins_reported", "ins_claim",
        "loan_type", "repayment_status", "loan_help",
        "elec_issue", "water_need", "fodder_need", "work_type",
        "support_type", "beneficiary",
    ]
    for k in keys_to_clear:
        if k in st.session_state:
            del st.session_state[k]


# ──────────────────────────────────────────────
# 2. GLASSMORPHISM DESIGN SYSTEM (CSS)
# ──────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap');

    /* =====================================================
       GLASSMORPHISM DESIGN SYSTEM — YOJNA SETU AI
       Palette: Deep Forest Night + Emerald + Harvest Gold
       ===================================================== */

    html, body, [class*="css"] {
        font-family: 'Outfit', 'Noto Sans Devanagari', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }

    /* Force dark gradient background on ALL Streamlit wrapper layers */
    html, body,
    [data-testid="stAppViewContainer"],
    [data-testid="stAppViewContainer"] > .main,
    .stApp,
    #root,
    .main > .block-container {
        background: linear-gradient(135deg,
            #0a1628 0%, #0d2137 15%, #0f3325 30%,
            #1a4a2e 45%, #0e2d1a 60%, #0c1e32 75%,
            #071224 100%) !important;
        background-attachment: fixed !important;
    }

    /* -- Rich Gradient Background (primary) -- */
    .stApp {
        background: linear-gradient(135deg,
            #0a1628 0%, #0d2137 15%, #0f3325 30%,
            #1a4a2e 45%, #0e2d1a 60%, #0c1e32 75%,
            #071224 100%) !important;
        background-attachment: fixed !important;
        min-height: 100vh;
        color: rgba(209, 250, 229, 0.90);
    }

    /* -- Main content text -- */
    .stApp p, .stApp span, .stApp li,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] span,
    [data-testid="stMarkdownContainer"] li,
    .stMarkdown p, .stMarkdown span, .stMarkdown li {
        color: rgba(209, 250, 229, 0.88) !important;
    }

    .stApp h1, .stApp h2, .stApp h3, .stApp h4,
    [data-testid="stMarkdownContainer"] h1,
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] h4,
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #86efac !important;
        text-shadow: 0 0 22px rgba(134,239,172,0.18);
    }

    /* Widget Labels */
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    [data-testid="stWidgetLabel"] span {
        color: rgba(134, 239, 172, 0.92) !important;
        font-weight: 600 !important;
    }

    /* Radio buttons on dark bg */
    div[data-testid="stRadio"] label,
    div[data-testid="stRadio"] [role="radiogroup"] label,
    div[data-testid="stRadio"] [role="radiogroup"] label p,
    div[data-testid="stRadio"] [role="radiogroup"] p,
    div[data-testid="stRadio"] [role="radiogroup"] span,
    div[data-testid="stRadio"] [data-testid="stWidgetLabel"] p,
    div[data-baseweb="radio"] div,
    div[data-baseweb="radio"] p,
    div[data-baseweb="radio"] span,
    div[data-baseweb="radio"] label {
        color: rgba(209, 250, 229, 0.88) !important;
        font-weight: 500 !important;
    }

    /* Selectbox text */
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div,
    div[data-testid="stSelectbox"] label,
    div[data-testid="stSelectbox"] p,
    div[data-testid="stMultiSelect"] label,
    div[data-testid="stMultiSelect"] p {
        color: rgba(209, 250, 229, 0.92) !important;
    }

    /* Caption */
    .stCaption, small,
    [data-testid="stCaptionContainer"] p {
        color: rgba(134, 239, 172, 0.55) !important;
    }

    /* -- Government Badge -- */
    .gov-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(45, 106, 79, 0.28);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        color: #86efac;
        border: 1px solid rgba(134, 239, 172, 0.32);
        border-radius: 30px;
        padding: 6px 16px;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 8px;
        letter-spacing: 0.4px;
        box-shadow: 0 2px 12px rgba(45,106,79,0.22), inset 0 1px 0 rgba(255,255,255,0.10);
        transition: all 0.3s ease;
    }
    .gov-badge:hover {
        background: rgba(45, 106, 79, 0.42);
        box-shadow: 0 4px 20px rgba(45,106,79,0.32);
    }

    /* -- Hero Banner: Glassmorphism -- */
    .agri-hero-banner {
        background: linear-gradient(135deg,
            rgba(27, 67, 50, 0.72) 0%,
            rgba(12, 38, 22, 0.80) 50%,
            rgba(8, 22, 42, 0.78) 100%);
        backdrop-filter: blur(24px) saturate(160%);
        -webkit-backdrop-filter: blur(24px) saturate(160%);
        color: #FFFFFF;
        border-radius: 24px;
        padding: 30px 34px;
        box-shadow:
            0 12px 40px rgba(0, 0, 0, 0.36),
            inset 0 1px 0 rgba(255, 255, 255, 0.14),
            inset 0 -1px 0 rgba(0,0,0,0.10);
        margin-bottom: 18px;
        border: 1px solid rgba(134, 239, 172, 0.18);
        position: relative;
        overflow: hidden;
    }
    .agri-hero-banner::before {
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(134,239,172,0.65), rgba(251,191,36,0.50), transparent);
        border-radius: 24px 24px 0 0;
    }

    .hero-header-row {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        flex-wrap: wrap;
        gap: 12px;
    }
    .hero-title {
        font-size: 29px; font-weight: 700;
        color: #FFFFFF;
        margin: 0 0 6px 0; line-height: 1.25;
        letter-spacing: -0.4px;
        text-shadow: 0 2px 14px rgba(0,0,0,0.28);
    }
    .hero-tagline {
        font-size: 15.5px; font-weight: 400;
        color: rgba(219, 255, 232, 0.92);
        margin: 0 0 10px 0; line-height: 1.45;
    }
    .hero-desc {
        font-size: 14px;
        color: rgba(209, 250, 229, 0.80);
        line-height: 1.58; margin: 0 0 16px 0; max-width: 900px;
    }

    /* -- Feature Cards -- */
    .agri-features-row {
        display: flex; flex-wrap: wrap; gap: 12px; margin-top: 14px;
    }
    .feature-card {
        flex: 1 1 220px;
        background: rgba(255, 255, 255, 0.07);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.13);
        border-radius: 16px;
        padding: 14px 16px;
        transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
        box-sizing: border-box;
        position: relative; overflow: hidden;
    }
    .feature-card:hover {
        background: rgba(255, 255, 255, 0.12);
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 14px 30px rgba(0,0,0,0.24);
        border-color: rgba(134, 239, 172, 0.28);
    }
    .feature-icon { font-size: 22px; margin-bottom: 6px; filter: drop-shadow(0 2px 5px rgba(0,0,0,0.25)); }
    .feature-title { font-size: 14px; font-weight: 700; color: #FFFFFF; margin-bottom: 4px; letter-spacing: 0.2px; }
    .feature-desc { font-size: 12px; color: rgba(209, 250, 229, 0.78); line-height: 1.48; }

    /* -- Disclaimer Card: Amber Glass -- */
    .agri-disclaimer-card {
        background: rgba(120, 70, 10, 0.20);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(251, 191, 36, 0.25);
        border-left: 4px solid rgba(251, 191, 36, 0.68);
        border-radius: 14px;
        padding: 13px 18px;
        margin-bottom: 18px;
        box-shadow: 0 4px 20px rgba(120, 70, 10, 0.14);
    }
    .disclaimer-title { font-weight: 700; font-size: 13.5px; color: #fbbf24; margin-bottom: 4px; letter-spacing: 0.2px; }
    .disclaimer-text { font-size: 12.5px; color: rgba(253, 230, 138, 0.86); line-height: 1.52; }

    /* -- Metric Containers -- */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.06) !important;
        backdrop-filter: blur(18px) !important;
        -webkit-backdrop-filter: blur(18px) !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-top: 2px solid rgba(134, 239, 172, 0.48) !important;
        border-radius: 18px !important;
        padding: 16px 20px !important;
        box-shadow: 0 6px 24px rgba(0,0,0,0.22), inset 0 1px 0 rgba(255,255,255,0.10) !important;
        transition: all 0.3s ease !important;
    }
    [data-testid="stMetric"]:hover {
        background: rgba(255, 255, 255, 0.10) !important;
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(0,0,0,0.28), 0 0 0 1px rgba(134,239,172,0.12) !important;
    }
    [data-testid="stMetricValue"] {
        color: #86efac !important; font-weight: 700;
        font-size: 1.9rem !important;
        text-shadow: 0 0 24px rgba(134,239,172,0.28);
    }
    [data-testid="stMetricLabel"] {
        color: rgba(209, 250, 229, 0.78) !important;
        font-size: 13px; font-weight: 500;
    }

    /* -- Stepper -- */
    .stepper-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: rgba(255, 255, 255, 0.055);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.11);
        border-radius: 18px;
        padding: 14px 26px;
        margin-bottom: 24px;
        box-shadow: 0 6px 28px rgba(0,0,0,0.24), inset 0 1px 0 rgba(255,255,255,0.09);
    }
    .step-node {
        display: flex; align-items: center; gap: 8px;
        font-size: 13px; font-weight: 500;
        color: rgba(209, 250, 229, 0.45);
        transition: all 0.3s ease;
    }
    .step-node.active  { color: #86efac; font-weight: 700; }
    .step-node.completed { color: rgba(134,239,172,0.72); font-weight: 600; }
    .step-label { font-size: 13px; font-weight: inherit; color: inherit; }
    .step-circle {
        width: 32px; height: 32px; border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 13px; font-weight: 700;
        background: rgba(255,255,255,0.07);
        color: rgba(209,250,229,0.48);
        border: 1px solid rgba(255,255,255,0.11);
        transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
    }
    .step-node.active .step-circle {
        background: linear-gradient(135deg, #22c55e, #16a34a);
        color: #FFFFFF; border: none;
        box-shadow: 0 0 0 3px rgba(134,239,172,0.28), 0 4px 16px rgba(34,197,94,0.42);
        animation: pulseGlow 2.2s ease-in-out infinite;
    }
    @keyframes pulseGlow {
        0%,100% { box-shadow: 0 0 0 3px rgba(134,239,172,0.28), 0 4px 16px rgba(34,197,94,0.42); }
        50%      { box-shadow: 0 0 0 6px rgba(134,239,172,0.16), 0 6px 22px rgba(34,197,94,0.58); }
    }
    .step-node.completed .step-circle {
        background: rgba(45,106,79,0.55);
        color: #86efac;
        border-color: rgba(134,239,172,0.28);
    }
    .step-divider {
        flex: 1; height: 1.5px;
        background: rgba(255,255,255,0.08);
        margin: 0 10px; border-radius: 2px;
        transition: all 0.4s ease;
    }
    .step-divider.completed {
        background: linear-gradient(90deg, rgba(34,197,94,0.60), rgba(134,239,172,0.38));
    }

    /* -- Summary Pill Box -- */
    .summary-pill-box {
        display: flex; align-items: center;
        justify-content: space-between; flex-wrap: wrap; gap: 10px;
        background: rgba(34,197,94,0.07);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(134,239,172,0.20);
        border-radius: 14px; padding: 12px 18px; margin-bottom: 18px;
    }
    .summary-pill-text { font-size: 14px; color: #86efac; font-weight: 600; }

    /* -- Step Badge -- */
    .step-badge {
        display: inline-block;
        background: rgba(34,197,94,0.14); backdrop-filter: blur(8px);
        color: #86efac; font-size: 12px; font-weight: 700;
        padding: 4px 14px; border-radius: 20px;
        border: 1px solid rgba(134,239,172,0.26);
        margin-bottom: 10px; letter-spacing: 0.4px;
    }

    /* -- Problem Cards -- */
    .problem-card-box {
        background: rgba(255,255,255,0.055);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid rgba(255,255,255,0.11);
        border-radius: 18px; padding: 18px 20px;
        transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
        min-height: 135px;
        box-shadow: 0 4px 22px rgba(0,0,0,0.22);
        margin-bottom: 8px; position: relative; overflow: hidden;
    }
    .problem-card-box::before {
        content:""; position:absolute; top:0;left:0;right:0; height:1px;
        background: linear-gradient(90deg,transparent,rgba(255,255,255,0.18),transparent);
    }
    .problem-card-box:hover {
        border-color: rgba(134,239,172,0.34);
        transform: translateY(-5px) scale(1.01);
        background: rgba(255,255,255,0.09);
        box-shadow: 0 14px 36px rgba(0,0,0,0.30), 0 0 0 1px rgba(134,239,172,0.14);
    }
    .problem-card-box.selected {
        border-color: rgba(134,239,172,0.52);
        background: rgba(34,197,94,0.11);
        box-shadow: 0 8px 30px rgba(34,197,94,0.18), 0 0 0 1px rgba(134,239,172,0.22);
    }
    .problem-card-header {
        display: flex; align-items: center;
        justify-content: space-between; margin-bottom: 8px;
    }
    .problem-card-icon { font-size: 28px; filter: drop-shadow(0 2px 6px rgba(0,0,0,0.30)); }
    .selected-badge-pill {
        background: linear-gradient(135deg,#16a34a,#15803d);
        color:#FFFFFF; font-size:11px; font-weight:700;
        padding:3px 10px; border-radius:14px;
        box-shadow: 0 2px 8px rgba(34,197,94,0.38);
    }
    .problem-card-title {
        font-size: 15px; font-weight: 700;
        color: rgba(255,255,255,0.96);
        margin-bottom: 5px; line-height: 1.35;
    }
    .problem-card-desc { font-size: 12px; color: rgba(209,250,229,0.68); line-height: 1.52; }

    /* -- Primary Button -- */
    button[kind="primary"] {
        background: linear-gradient(135deg,#16a34a 0%,#15803d 55%,#166534 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(134,239,172,0.28) !important;
        border-radius: 12px !important;
        font-weight: 700 !important; font-size: 15px !important;
        padding: 10px 24px !important;
        box-shadow: 0 4px 22px rgba(22,163,74,0.38), inset 0 1px 0 rgba(255,255,255,0.16) !important;
        transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1) !important;
        letter-spacing: 0.3px !important;
        text-shadow: 0 1px 4px rgba(0,0,0,0.22) !important;
    }
    button[kind="primary"]:hover {
        background: linear-gradient(135deg,#15803d 0%,#166534 55%,#14532d 100%) !important;
        box-shadow: 0 8px 30px rgba(22,163,74,0.50), inset 0 1px 0 rgba(255,255,255,0.20) !important;
        transform: translateY(-2px) scale(1.02) !important;
        border-color: rgba(134,239,172,0.45) !important;
    }

    /* -- Secondary Button -- */
    button[kind="secondary"] {
        background: rgba(255,255,255,0.07) !important;
        backdrop-filter: blur(12px) !important;
        border: 1px solid rgba(255,255,255,0.16) !important;
        color: rgba(209,250,229,0.90) !important;
        border-radius: 10px !important; font-weight: 500 !important;
        transition: all 0.25s ease !important;
    }
    button[kind="secondary"]:hover {
        background: rgba(255,255,255,0.11) !important;
        border-color: rgba(134,239,172,0.28) !important;
        transform: translateY(-1px) !important;
    }

    /* -- Tabs -- */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        border-bottom: 1px solid rgba(255,255,255,0.09);
        padding-bottom: 4px; background: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        background: rgba(255,255,255,0.055);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 10px 10px 0 0;
        padding: 9px 18px; font-weight: 500;
        color: rgba(209,250,229,0.62);
        font-size: 14px; transition: all 0.25s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255,255,255,0.09);
        color: rgba(209,250,229,0.90);
    }
    .stTabs [aria-selected="true"] {
        background: rgba(34,197,94,0.14) !important;
        backdrop-filter: blur(16px) !important;
        color: #86efac !important;
        border-color: rgba(134,239,172,0.28) !important;
        border-bottom: 2px solid #22c55e !important;
        font-weight: 700 !important;
        box-shadow: 0 -2px 14px rgba(34,197,94,0.14) !important;
    }

    /* -- Expanders -- */
    .streamlit-expanderHeader,
    [data-testid="stExpander"] > details > summary {
        background: rgba(255,255,255,0.055) !important;
        backdrop-filter: blur(14px) !important;
        border-radius: 12px !important;
        font-weight: 600;
        color: rgba(209,250,229,0.90) !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        padding: 10px 16px !important;
        transition: all 0.25s ease !important;
    }
    [data-testid="stExpander"] > details > summary:hover {
        background: rgba(255,255,255,0.09) !important;
        border-color: rgba(134,239,172,0.22) !important;
    }
    [data-testid="stExpander"] > details[open] > summary {
        border-radius: 12px 12px 0 0 !important;
        border-color: rgba(134,239,172,0.24) !important;
        background: rgba(34,197,94,0.09) !important;
    }

    /* -- Sidebar -- */
    section[data-testid="stSidebar"] {
        background: rgba(8,18,34,0.88) !important;
        backdrop-filter: blur(28px) !important;
        -webkit-backdrop-filter: blur(28px) !important;
        border-right: 1px solid rgba(134,239,172,0.14) !important;
        box-shadow: 4px 0 36px rgba(0,0,0,0.32) !important;
    }
    section[data-testid="stSidebar"] *,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div {
        color: rgba(209,250,229,0.88) !important;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
    section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
        color: #86efac !important;
    }

    /* -- Input Fields -- */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-testid="stTextInput"] input,
    div[data-testid="stTextArea"] textarea {
        background: rgba(255,255,255,0.07) !important;
        backdrop-filter: blur(12px) !important;
        border: 1px solid rgba(255,255,255,0.13) !important;
        border-radius: 10px !important;
        color: rgba(209,250,229,0.95) !important;
        transition: all 0.25s ease !important;
    }
    div[data-testid="stTextInput"] input:focus,
    div[data-testid="stTextArea"] textarea:focus {
        border-color: rgba(134,239,172,0.42) !important;
        box-shadow: 0 0 0 2px rgba(34,197,94,0.12) !important;
        background: rgba(255,255,255,0.10) !important;
    }

    /* -- Dropdown menus -- */
    ul[data-baseweb="menu"] {
        background: rgba(8,22,18,0.94) !important;
        backdrop-filter: blur(22px) !important;
        border: 1px solid rgba(134,239,172,0.18) !important;
        border-radius: 12px !important;
    }
    ul[data-baseweb="menu"] li {
        color: rgba(209,250,229,0.88) !important;
        transition: background 0.2s ease !important;
    }
    ul[data-baseweb="menu"] li:hover {
        background: rgba(34,197,94,0.12) !important;
    }

    /* -- Dividers -- */
    hr {
        border: none !important; height: 1px !important;
        background: linear-gradient(90deg,transparent,rgba(134,239,172,0.24),rgba(251,191,36,0.14),transparent) !important;
        margin: 1.2rem 0 !important;
    }

    /* -- Multiselect tags -- */
    span[data-baseweb="tag"] {
        background: rgba(34,197,94,0.17) !important;
        border: 1px solid rgba(134,239,172,0.28) !important;
        border-radius: 8px !important; color: #86efac !important;
    }

    /* -- Scrollbar -- */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: rgba(255,255,255,0.03); }
    ::-webkit-scrollbar-thumb { background: rgba(134,239,172,0.28); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(134,239,172,0.48); }

    /* -- Fade-in animation -- */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(10px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    .stMarkdown, [data-testid="stExpander"], [data-testid="stMetric"] {
        animation: fadeInUp 0.45s ease both;
    }

    /* -- Main block padding -- */
    .main .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 3rem !important;
    }

    /* =====================================================
       ANIMATION LIBRARY — PREMIUM MICRO-INTERACTIONS
       ===================================================== */

    /* ── 1. Page-load shimmer sweep across hero banner ── */
    @keyframes shimmerSweep {
        0%   { background-position: -200% center; }
        100% { background-position: 200% center; }
    }

    .agri-hero-banner::after {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(
            105deg,
            transparent 30%,
            rgba(255,255,255,0.06) 50%,
            transparent 70%
        );
        background-size: 200% 100%;
        animation: shimmerSweep 4s ease-in-out infinite;
        border-radius: 24px;
        pointer-events: none;
    }

    /* ── 2. Floating animated background particles ── */
    @keyframes floatParticle {
        0%   { transform: translateY(0px) rotate(0deg);   opacity: 0.5; }
        33%  { transform: translateY(-18px) rotate(60deg); opacity: 0.85; }
        66%  { transform: translateY(-8px) rotate(120deg); opacity: 0.6; }
        100% { transform: translateY(0px) rotate(180deg); opacity: 0.5; }
    }

    /* ── 3. Staggered fade-in for column children ── */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(18px) scale(0.98); }
        to   { opacity: 1; transform: translateY(0)    scale(1); }
    }

    @keyframes fadeInLeft {
        from { opacity: 0; transform: translateX(-18px); }
        to   { opacity: 1; transform: translateX(0); }
    }

    @keyframes fadeInRight {
        from { opacity: 0; transform: translateX(18px); }
        to   { opacity: 1; transform: translateX(0); }
    }

    /* Apply staggered animation to columns */
    [data-testid="column"]:nth-child(1) { animation: fadeInUp 0.5s cubic-bezier(0.16,1,0.3,1) 0.05s both; }
    [data-testid="column"]:nth-child(2) { animation: fadeInUp 0.5s cubic-bezier(0.16,1,0.3,1) 0.15s both; }
    [data-testid="column"]:nth-child(3) { animation: fadeInUp 0.5s cubic-bezier(0.16,1,0.3,1) 0.25s both; }
    [data-testid="column"]:nth-child(4) { animation: fadeInUp 0.5s cubic-bezier(0.16,1,0.3,1) 0.35s both; }

    /* Stagger for all markdown blocks */
    .stMarkdown { animation: fadeInUp 0.5s cubic-bezier(0.16,1,0.3,1) both; }

    /* ── 4. Metric card count-up bounce ── */
    @keyframes metricBounce {
        0%   { transform: scale(0.8) translateY(8px); opacity: 0; }
        60%  { transform: scale(1.06) translateY(-3px); opacity: 1; }
        80%  { transform: scale(0.97); }
        100% { transform: scale(1) translateY(0); opacity: 1; }
    }

    [data-testid="stMetric"] {
        animation: metricBounce 0.65s cubic-bezier(0.16,1,0.3,1) both !important;
    }
    [data-testid="column"]:nth-child(1) [data-testid="stMetric"] { animation-delay: 0.10s !important; }
    [data-testid="column"]:nth-child(2) [data-testid="stMetric"] { animation-delay: 0.20s !important; }
    [data-testid="column"]:nth-child(3) [data-testid="stMetric"] { animation-delay: 0.30s !important; }
    [data-testid="column"]:nth-child(4) [data-testid="stMetric"] { animation-delay: 0.40s !important; }

    /* ── 5. Feature card shimmer on hover ── */
    @keyframes cardShimmer {
        0%   { background-position: -150% center; opacity: 0; }
        40%  { opacity: 1; }
        100% { background-position: 200% center; opacity: 0; }
    }

    .feature-card::after {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(
            105deg,
            transparent 20%,
            rgba(255,255,255,0.10) 50%,
            transparent 80%
        );
        background-size: 200% 100%;
        border-radius: 16px;
        opacity: 0;
        pointer-events: none;
    }
    .feature-card:hover::after {
        animation: cardShimmer 0.75s ease forwards;
    }

    /* ── 6. Problem card entrance with spring ── */
    @keyframes cardSpringIn {
        0%   { opacity: 0; transform: translateY(20px) scale(0.95); }
        65%  { opacity: 1; transform: translateY(-4px) scale(1.01); }
        82%  { transform: translateY(2px) scale(0.995); }
        100% { transform: translateY(0) scale(1); opacity: 1; }
    }

    .problem-card-box {
        animation: cardSpringIn 0.55s cubic-bezier(0.16,1,0.3,1) both;
    }

    /* ── 7. Pulsing glow ring on active step (enhanced) ── */
    @keyframes pulseGlow {
        0%,100% {
            box-shadow: 0 0 0 3px rgba(134,239,172,0.28),
                        0 4px 16px rgba(34,197,94,0.42);
        }
        50% {
            box-shadow: 0 0 0 8px rgba(134,239,172,0.12),
                        0 8px 28px rgba(34,197,94,0.62),
                        0 0 40px rgba(34,197,94,0.20);
        }
    }

    /* ── 8. Gradient border shimmer on stepper container ── */
    @keyframes borderShimmer {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .stepper-container {
        background-size: 200% 200%;
        animation: none;
        position: relative;
    }

    .stepper-container::before {
        content: '';
        position: absolute;
        inset: 0;
        border-radius: 18px;
        padding: 1px;
        background: linear-gradient(90deg,
            rgba(134,239,172,0.10),
            rgba(251,191,36,0.18),
            rgba(134,239,172,0.10),
            rgba(56,189,248,0.12),
            rgba(134,239,172,0.10)
        );
        background-size: 300% 100%;
        animation: borderShimmer 5s linear infinite;
        -webkit-mask: linear-gradient(#fff 0 0) content-box,
                      linear-gradient(#fff 0 0);
        -webkit-mask-composite: xor;
        mask-composite: exclude;
        pointer-events: none;
    }

    /* ── 9. Hero title text shimmer ── */
    @keyframes textShimmer {
        0%   { background-position: -200% center; }
        100% { background-position: 200% center; }
    }

    .hero-title {
        background: linear-gradient(
            90deg,
            #ffffff 0%,
            #86efac 35%,
            #ffffff 50%,
            #fbbf24 75%,
            #ffffff 100%
        );
        background-size: 250% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: textShimmer 5s linear infinite;
    }

    /* ── 10. Bouncing entrance for gov badge ── */
    @keyframes badgeDrop {
        0%   { opacity: 0; transform: translateY(-14px) scale(0.9); }
        65%  { transform: translateY(3px) scale(1.02); }
        82%  { transform: translateY(-2px) scale(0.99); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }

    .gov-badge {
        animation: badgeDrop 0.65s cubic-bezier(0.16,1,0.3,1) 0.1s both;
    }

    /* ── 11. Disclaimer card slide-in ── */
    @keyframes slideInLeft {
        from { opacity: 0; transform: translateX(-16px); }
        to   { opacity: 1; transform: translateX(0); }
    }

    .agri-disclaimer-card {
        animation: slideInLeft 0.55s cubic-bezier(0.16,1,0.3,1) 0.3s both;
    }

    /* ── 12. Expander slide-down reveal ── */
    @keyframes expandReveal {
        from { opacity: 0; transform: translateY(-8px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    [data-testid="stExpander"] {
        animation: expandReveal 0.4s ease both;
    }

    /* ── 13. Summary pill bounce ── */
    @keyframes pillSlideIn {
        from { opacity: 0; transform: scale(0.92) translateY(6px); }
        to   { opacity: 1; transform: scale(1)    translateY(0); }
    }

    .summary-pill-box {
        animation: pillSlideIn 0.5s cubic-bezier(0.16,1,0.3,1) 0.1s both;
    }

    /* ── 14. Step badge ping ── */
    @keyframes badgePing {
        0%   { transform: scale(1); }
        20%  { transform: scale(1.06); }
        40%  { transform: scale(0.98); }
        60%  { transform: scale(1.03); }
        80%  { transform: scale(0.99); }
        100% { transform: scale(1); }
    }

    .step-badge {
        animation: badgePing 0.7s cubic-bezier(0.16,1,0.3,1) 0.2s both;
    }

    /* ── 15. Sidebar slide-in ── */
    section[data-testid="stSidebar"] {
        animation: fadeInLeft 0.55s cubic-bezier(0.16,1,0.3,1) both !important;
    }

    /* ── 16. Tab active indicator pulse ── */
    @keyframes tabActivePulse {
        0%,100% { box-shadow: 0 -2px 14px rgba(34,197,94,0.14); }
        50%      { box-shadow: 0 -2px 22px rgba(34,197,94,0.30); }
    }

    .stTabs [aria-selected="true"] {
        animation: tabActivePulse 2.5s ease-in-out infinite !important;
    }

    /* ── 17. Button ripple effect ── */
    @keyframes ripple {
        from { box-shadow: 0 0 0 0 rgba(34,197,94,0.55); }
        to   { box-shadow: 0 0 0 20px rgba(34,197,94,0); }
    }

    button[kind="primary"]:active {
        animation: ripple 0.4s ease-out !important;
    }

    /* ── 18. Floating welcome card entrance ── */
    @keyframes welcomeFloat {
        0%   { opacity: 0; transform: translateY(30px) scale(0.96); }
        60%  { opacity: 1; transform: translateY(-6px) scale(1.005); }
        80%  { transform: translateY(3px) scale(0.998); }
        100% { transform: translateY(0) scale(1); opacity: 1; }
    }

    /* ── 19. Continuous gentle float for hero image ── */
    @keyframes gentleFloat {
        0%,100% { transform: translateY(0px); }
        50%      { transform: translateY(-6px); }
    }

    /* ── 20. Glowing divider pulse ── */
    @keyframes dividerPulse {
        0%,100% { opacity: 0.5; }
        50%      { opacity: 1; }
    }

    hr {
        animation: dividerPulse 3.5s ease-in-out infinite !important;
    }

    /* ── 21. Metric value glow breathe ── */
    @keyframes valueGlow {
        0%,100% { text-shadow: 0 0 12px rgba(134,239,172,0.22); }
        50%      { text-shadow: 0 0 28px rgba(134,239,172,0.55), 0 0 50px rgba(34,197,94,0.18); }
    }

    [data-testid="stMetricValue"] {
        animation: valueGlow 3s ease-in-out infinite !important;
    }

    /* ── 22. Scroll-triggered section reveal (CSS-only version) ── */
    [data-testid="stVerticalBlock"] > [data-testid="stVerticalBlock"] {
        animation: fadeInUp 0.5s cubic-bezier(0.16,1,0.3,1) both;
    }

    /* ── 23. Problem card selected pulse border ── */
    @keyframes selectedBorderPulse {
        0%,100% { border-color: rgba(134,239,172,0.52); box-shadow: 0 8px 30px rgba(34,197,94,0.18), 0 0 0 1px rgba(134,239,172,0.22); }
        50%      { border-color: rgba(134,239,172,0.80); box-shadow: 0 10px 36px rgba(34,197,94,0.30), 0 0 0 2px rgba(134,239,172,0.35); }
    }

    .problem-card-box.selected {
        animation: selectedBorderPulse 2s ease-in-out infinite !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


def render_stepper(current_step: int):
    """Renders the 4-step visual progress stepper."""
    steps = [
        (1, t("stepper_location")),
        (2, t("stepper_problem")),
        (3, t("stepper_details")),
        (4, t("stepper_assistance")),
    ]
    html_parts = ['<div class="stepper-container">']
    for idx, (s_num, s_name) in enumerate(steps):
        status_cls = "completed" if current_step > s_num else ("active" if current_step == s_num else "")
        check_or_num = "✓" if current_step > s_num else str(s_num)
        html_parts.append(
            f'<div class="step-node {status_cls}">'
            f'<div class="step-circle">{check_or_num}</div>'
            f'<span class="step-label">{s_name}</span>'
            '</div>'
        )
        if idx < len(steps) - 1:
            divider_cls = "completed" if current_step > s_num else ""
            html_parts.append(f'<div class="step-divider {divider_cls}"></div>')
    html_parts.append('</div>')
    st.markdown("".join(html_parts), unsafe_allow_html=True)


# ──────────────────────────────────────────────
# 3. TOP BRANDING & PROMINENT LANGUAGE SELECTOR
# ──────────────────────────────────────────────
top_c1, top_c2 = st.columns([3, 1.2])

with top_c1:
    st.markdown(f'<div class="gov-badge">🌾 {t("app_badge")}</div>', unsafe_allow_html=True)

with top_c2:
    current_lang = get_current_language()
    lang_choice = st.radio(
        "🌐 " + t("select_language"),
        options=["मराठी", "English"],
        index=0 if current_lang == "mr" else 1,
        horizontal=True,
        key="top_language_toggle",
    )
    target_lang = "mr" if lang_choice == "मराठी" else "en"
    if target_lang != current_lang:
        set_language(target_lang)
        st.rerun()

# ──────────────────────────────────────────────
# 4. REDESIGNED AGRICULTURAL WELCOME SCREEN
# ──────────────────────────────────────────────
hero_banner_html = (
    '<div class="agri-hero-banner">'
    '<div class="hero-header-row">'
    '<div>'
    f'<h1 class="hero-title">{t("app_title")}</h1>'
    f'<p class="hero-tagline">{t("app_tagline")}</p>'
    '</div>'
    '</div>'
    f'<p class="hero-desc">{t("welcome_description")}</p>'
    '<div class="agri-features-row">'
    '<div class="feature-card">'
    '<div class="feature-icon">🎯</div>'
    f'<div class="feature-title">{t("feature_1_title")}</div>'
    f'<div class="feature-desc">{t("feature_1_desc")}</div>'
    '</div>'
    '<div class="feature-card">'
    '<div class="feature-icon">🤖</div>'
    f'<div class="feature-title">{t("feature_2_title")}</div>'
    f'<div class="feature-desc">{t("feature_2_desc")}</div>'
    '</div>'
    '<div class="feature-card">'
    '<div class="feature-icon">📄</div>'
    f'<div class="feature-title">{t("feature_3_title")}</div>'
    f'<div class="feature-desc">{t("feature_3_desc")}</div>'
    '</div>'
    '</div>'
    '</div>'
)
st.markdown(hero_banner_html, unsafe_allow_html=True)

# Statutory Disclaimer Banner
disclaimer_banner_html = (
    '<div class="agri-disclaimer-card">'
    f'<div class="disclaimer-title">{t("disclaimer_title")}</div>'
    f'<div class="disclaimer-text">{t("disclaimer_body")}</div>'
    '</div>'
)
st.markdown(disclaimer_banner_html, unsafe_allow_html=True)

# Summary Knowledge Base Metrics Banner — Strictly Verified Official Schemes
all_schemes = get_structured_schemes(verified_only=True, include_expired=False)
verified_count = len(all_schemes)

metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
with metric_col1:
    st.metric(t("metric_verified_measures"), verified_count, help=t("metric_verified_help"))
with metric_col2:
    st.metric(t("metric_resolutions"), verified_count, help=t("metric_resolutions_help"))
with metric_col3:
    st.metric(t("metric_categories"), 6, help=t("metric_categories_help"))
with metric_col4:
    st.metric(t("metric_integrity"), t("metric_integrity_val"), help=t("metric_integrity_help"))

st.divider()


# ──────────────────────────────────────────────
# 5. SIDEBAR — FARMER LOCATION & SETTINGS
# ──────────────────────────────────────────────
st.sidebar.markdown(
    f'<div style="text-align: right; margin-bottom: 6px;"><span style="font-size: 13px; color: #4A5568;">🌐 <b>{"मराठी (सक्रिय)" if get_current_language() == "mr" else "English (Active)"}</b></span></div>',
    unsafe_allow_html=True,
)
st.sidebar.header(t("sidebar_location_header"))
st.sidebar.markdown(t("sidebar_location_desc"))

# Display current location in sidebar
cur_d = st.session_state.get("farmer_district", "-- Select --")
cur_t = st.session_state.get("farmer_taluka", "All Talukas")
cur_d_disp = get_localized_district(cur_d) if cur_d != "-- Select --" else t("district_select_default")
cur_t_disp = ("सर्व तालुके" if get_current_language() == "mr" else "All Talukas") if cur_t == "All Talukas" else get_localized_taluka(cur_t)

if cur_d != "-- Select --":
    st.sidebar.success(f"📍 **{t('summary_card_location')}:**  \n{cur_d_disp} — {cur_t_disp}")
    if st.sidebar.button(f"✏️ {t('btn_change_location')}", key="sidebar_change_loc_btn"):
        st.session_state["wizard_step"] = 1
        st.rerun()
else:
    st.sidebar.info(f"📍 {t('district_select_default')}")

st.sidebar.markdown("---")

verified_only_filter = True
include_expired_box = False

st.sidebar.info(f"**{t('trust_guarantee_title')}**: {t('trust_guarantee_text')}")

# Retrieve Groq API key for the RAG assistant (preferred)
_groq_key = os.getenv("GROQ_API_KEY", "").strip()
_env_groq = os.getenv("GROQ_API_KEY", "").strip()
_active_groq = st.session_state.get("groq_api_key_input", _groq_key) or _groq_key
if _active_groq:
    os.environ["GROQ_API_KEY"] = _active_groq
    st.sidebar.success("Groq API key loaded.")
else:
    st.sidebar.info("Groq API key not set.")

try:
    import chromadb
    st.sidebar.success(t("chroma_ready"))
except ImportError:
    st.sidebar.error(t("chroma_missing"))

with st.sidebar.expander(t("api_key_expander"), expanded=(not bool(_active_groq))):
    st.markdown(t("api_key_desc"))
    entered_key = st.text_input(
        t("api_key_label"),
        value=_active_groq,
        type="password",
        key="groq_api_key_input",
        help=t("api_key_help"),
    )
    if entered_key.strip() and entered_key.strip() != _groq_key:
        os.environ["GROQ_API_KEY"] = entered_key.strip()
        save_col1, _ = st.columns([1, 1])
        if save_col1.button(t("save_env_btn"), use_container_width=True):
            env_path = os.path.join(os.path.dirname(__file__), ".env")
            lines = []
            if os.path.exists(env_path):
                with open(env_path, "r", encoding="utf-8") as f:
                    lines = [ln for ln in f.read().splitlines() if not ln.startswith("GROQ_API_KEY=") and not ln.startswith("GROQ_API_KEY=")]
            lines.insert(0, f"GROQ_API_KEY={entered_key.strip()}")
            if not any(ln.startswith("DB_TYPE=") for ln in lines):
                lines.append("DB_TYPE=sqlite")
            with open(env_path, "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
            st.sidebar.success(t("saved_env_msg"))
            st.rerun()


# ──────────────────────────────────────────────
# 6. HELPER FUNCTIONS TO RENDER RESULTS
# ──────────────────────────────────────────────

def render_matched_scheme_card(match: SchemeMatch):
    """Renders an explainable match card for the Drought Relief Explorer tab."""
    scheme = match.scheme_details
    is_verified = match.is_verified

    status_tag = t("tag_verified_gr") if is_verified else t("tag_prototype_sample")
    govt_text = t("rec_govt_suffix")
    card_title = f"{match.scheme_name} ({match.launched_by} {govt_text})"

    with st.expander(f"📌 {card_title}  —  [{match.match_status}]", expanded=True):
        if is_verified:
            st.success(
                f"**{t('rec_status_label')}:** {status_tag}  \n"
                f"**{t('rec_last_verified_label')}:** `{match.last_verified_date}`  \n"
                f"**{t('rec_source_label')}:** {match.verification_source}"
            )
        else:
            st.warning(t("unverified_warning_card"))

        b_col1, b_col2, b_col3, b_col4 = st.columns(4)
        with b_col1:
            cat_display = get_localized_category(match.category)
            st.markdown(f"**🏛️ {t('t2_cat_filter')}:**  \n`{cat_display}`")
        with b_col2:
            st.markdown(f"**📜 {t('card_source_type')}:**  \n`{match.source_type}`")
        with b_col3:
            st.markdown(f"**📍 {t('card_eligible_talukas')}:**  \n`{match.eligible_talukas}`")
        with b_col4:
            st.markdown(f"**⏱️ {t('card_effective_period')}:**  \n`{match.effective_period}`")

        st.markdown(f"**{t('card_purpose_objective')}**  \n{scheme.get('purpose', '')}")

        col_m1, col_m2 = st.columns(2)
        with col_m1:
            insurance_val = t("card_yes") if scheme.get('insurance_required') else t("card_no")
            st.markdown(f"**{t('card_assistance_type')}** `{scheme.get('assistance_type')}`")
            st.markdown(f"**{t('card_insurance_prereq')}** `{insurance_val}`")
        with col_m2:
            st.markdown(f"**{t('card_eligible_districts')}** {scheme.get('eligible_districts')}")
            st.markdown(f"**{t('card_eligible_crops')}** {scheme.get('eligible_crops')}")

        st.markdown("---")

        st.markdown(f"#### {t('results_why_matched')}")
        if match.reasons:
            for reason in match.reasons:
                st.markdown(f"- ✅ **{reason}**")
        else:
            st.info(t("rec_general_match"))

        st.markdown("---")

        st.markdown(f"#### {t('results_important_conditions')}")
        conditions = scheme.get("eligibility_conditions", [])
        if conditions:
            for c in conditions:
                mandatory_tag = t("rec_mandatory_tag") if c.get("is_mandatory") else t("rec_conditional_tag")
                st.markdown(f"- **[{mandatory_tag}] {c.get('category')}:** {c.get('condition_text')}")

        st.markdown("---")

        st.markdown(f"#### {t('results_documents_ready')}")
        docs = scheme.get("documents", [])
        if docs:
            for d in docs:
                doc_mandatory = t("rec_doc_mandatory") if d.get("is_mandatory") else t("rec_doc_conditional")
                doc_desc = f" — *{d['description']}*" if d.get("description") else ""
                st.markdown(f"- **[{doc_mandatory}]** **{d['document_name']}**{doc_desc}")

        st.markdown("---")

        url = match.official_source_url
        if url:
            st.markdown(f"🔗 **{t('results_official_link')}:** [{url}]({url})")

        st.caption(match.disclaimer)


def render_primary_recommendation_card(
    match: SchemeMatch,
    followup_answers: dict,
    problem_text: str,
):
    """Displays the SINGLE best-matched scheme as a structured 8-section card."""
    scheme = match.scheme_details
    is_verified = match.is_verified

    if is_verified and not match.is_expired:
        st.success(f"### {t('results_best_match_tag')}")
        label = t("rec_status_verified")
    elif match.is_expired:
        st.warning(f"### {t('rec_badge_expired')}")
        label = t("rec_status_expired")
    else:
        st.warning(f"### {t('rec_badge_unverified')}")
        label = t("rec_status_unverified")

    # ── Section 1: Recommended Assistance ──────────────────────────
    cat_name = get_localized_category(match.category)
    govt_text = t("rec_govt_suffix")
    loc_s_name = get_localized_scheme_name(match.scheme_name)
    loc_purpose = get_localized_scheme_purpose(match.scheme_name, scheme.get('purpose', ''))
    st.markdown(f"## 🎯 {loc_s_name}")
    st.markdown(f"*{match.launched_by} {govt_text} — {cat_name}*")
    st.markdown(f"**{label}**")
    st.markdown(f"**{t('rec_help_with')}** {loc_purpose}")
    st.divider()

    # ── Section 2: Why This Was Recommended ────────────────────────
    st.markdown(f"### {t('results_why_matched')}")
    st.markdown(f"**{t('rec_your_problem')}** {problem_text}")
    if match.reasons:
        for r in match.reasons:
            st.markdown(f"- ✅ {r}")
    else:
        st.info(t("rec_general_match"))
    st.divider()

    # ── Section 3: Progressive Eligibility Check Status ─────────────
    st.markdown(f"### {t('results_eligibility_status')}")
    st.caption(t("rec_elig_disclaimer"))

    assessment = build_eligibility_assessment(match, followup_answers)
    confirmed     = assessment["confirmed"]
    need_confirm  = assessment["need_to_confirm"]
    possible_issues = assessment["possible_issue"]

    elig_col1, elig_col2, elig_col3 = st.columns(3)
    with elig_col1:
        st.markdown(f"**✅ {t('rec_confirmed_answers')}:** {len(confirmed)}")
    with elig_col2:
        st.markdown(f"**❓ {t('rec_need_confirm')}:** {len(need_confirm)}")
    with elig_col3:
        st.markdown(f"**⚠️ {t('rec_possible_issues')}:** {len(possible_issues)}")

    if confirmed:
        with st.expander(t("rec_confirmed_expander", count=len(confirmed)), expanded=False):
            for item in confirmed:
                st.markdown(f"- {item}")

    if need_confirm:
        with st.expander(t("rec_need_confirm_expander", count=len(need_confirm)), expanded=True):
            st.caption(t("rec_need_confirm_caption"))
            for item in need_confirm:
                st.markdown(f"- {item}")

    if possible_issues:
        with st.expander(t("rec_possible_issues_expander", count=len(possible_issues)), expanded=True):
            st.caption(t("rec_possible_issues_caption"))
            for item in possible_issues:
                st.markdown(f"- {item}")

    st.divider()

    # ── Section 4: Important Conditions (THIS scheme only) ──────────
    with st.expander(f"📋 {t('results_important_conditions')}", expanded=False):
        st.caption(t("rec_conditions_caption", scheme_name=loc_s_name))
        conditions = scheme.get("eligibility_conditions", [])
        if conditions:
            for c in conditions:
                tag = t("rec_mandatory_tag") if c.get("is_mandatory") else t("rec_conditional_tag")
                cat_c = get_localized_condition_category(c.get('category', ''))
                txt_c = get_localized_condition_text(c.get('condition_text', ''))
                st.markdown(f"- **[{tag}] {cat_c}:** {txt_c}")
        else:
            st.info(t("rec_no_conditions"))

    st.divider()

    # ── Section 5: What You Should Do Next ──────────────────────────
    st.markdown(f"### {t('results_action_steps')}")

    next_steps = []
    if "PMFBY" in match.scheme_name or "Crop Insurance" in match.scheme_name:
        next_steps = [
            t("step_pmfby_1"),
            t("step_pmfby_2"),
            t("step_pmfby_3"),
            t("step_pmfby_4"),
        ]
    elif "SDRF" in match.scheme_name or "NDRF" in match.scheme_name or "Input Subsidy" in match.scheme_name:
        next_steps = [
            t("step_sdrf_1"),
            t("step_sdrf_2"),
            t("step_sdrf_3"),
            t("step_sdrf_4"),
        ]
    elif "Loan" in match.scheme_name or "Restructuring" in match.scheme_name:
        next_steps = [
            t("step_loan_1"),
            t("step_loan_2"),
            t("step_loan_3"),
            t("step_loan_4"),
        ]
    elif "Electricity" in match.scheme_name or "Baliraja" in match.scheme_name:
        next_steps = [
            t("step_elec_1"),
            t("step_elec_2"),
            t("step_elec_3"),
            t("step_elec_4"),
        ]
    elif "Fodder" in match.scheme_name or "Drinking" in match.scheme_name:
        next_steps = [
            t("step_fodder_1"),
            t("step_fodder_2"),
            t("step_fodder_3"),
            t("step_fodder_4"),
        ]
    elif "MGNREGA" in match.scheme_name or "EGS" in match.scheme_name:
        next_steps = [
            t("step_mgnrega_1"),
            t("step_mgnrega_2"),
            t("step_mgnrega_3"),
        ]
    else:
        next_steps = [
            t("step_default_1"),
            t("step_default_2"),
            t("step_default_3"),
            t("step_default_4"),
        ]

    for i, step in enumerate(next_steps, 1):
        st.markdown(f"{i}. {step}")

    st.divider()

    # ── Section 6: Documents to Keep Ready (THIS scheme only) ────────
    st.markdown(f"### {t('results_documents_ready')}")
    st.caption(t("rec_doc_caption", scheme_name=loc_s_name))
    docs = scheme.get("documents", [])
    if docs:
        for d in docs:
            tag = t("rec_doc_mandatory") if d.get("is_mandatory") else t("rec_doc_conditional")
            d_name = get_localized_document_name(d.get('document_name', ''))
            d_desc_txt = get_localized_document_desc(d.get('description', ''))
            desc = f" — *{d_desc_txt}*" if d_desc_txt else ""
            st.markdown(f"- **[{tag}]** **{d_name}**{desc}")
    else:
        st.info(t("rec_no_docs"))

    st.divider()

    # ── Section 7: Official Link ──────────────────────────────────────
    st.markdown(f"### {t('results_official_link')}")
    url = match.official_source_url
    if url:
        st.markdown(f"[{url}]({url})")
    else:
        st.info(t("rec_no_url"))

    # ── Section 8: Source Information ────────────────────────────────
    st.markdown(f"### {t('results_source_info')}")
    v_status = t("rec_verified_source_tag") if is_verified else t("rec_unverified_source_tag")
    st.markdown(
        f"- **{t('rec_status_label')}:** {v_status}  \n"
        f"- **{t('rec_source_label')}:** {match.verification_source or t('card_not_specified')}  \n"
        f"- **{t('rec_last_verified_label')}:** `{match.last_verified_date or t('card_unknown')}`  \n"
        f"- **{t('rec_source_type_label')}:** `{match.source_type}`"
    )

    st.divider()
    st.caption(ELIGIBILITY_DISCLAIMER)


def render_alternative_match_card(match: SchemeMatch):
    """Compact card for alternative matches shown in 'Explore Other Assistance'."""
    scheme = match.scheme_details
    is_verified = match.is_verified
    v_label = t("tag_verified_short") if is_verified else t("tag_sample_short")
    loc_s_name = get_localized_scheme_name(match.scheme_name)
    loc_purpose = get_localized_scheme_purpose(match.scheme_name, scheme.get('purpose', ''))

    with st.expander(
        f"{v_label} | {loc_s_name} — {get_localized_category(match.category)}",
        expanded=False,
    ):
        st.markdown(f"**{t('card_purpose')}** {loc_purpose[:250]}...")
        st.markdown(
            f"**{t('card_eligible_talukas')}** `{match.eligible_talukas}` | "
            f"**{t('card_effective_period')}** `{match.effective_period}`"
        )
        if match.reasons:
            st.markdown(f"**{t('results_why_matched')}:**")
            for r in match.reasons:
                st.markdown(f"- {r}")
        if match.official_source_url:
            st.markdown(f"🔗 [{match.official_source_url}]({match.official_source_url})")
        st.caption(
            f"{t('rec_source_label')}: {match.verification_source or t('card_not_specified')} | "
            f"{t('card_last_verified')} {match.last_verified_date or t('card_unknown')}"
        )


def render_problem_results(report: MatchingReport):
    """Main results renderer using ranked_matches."""
    profile = report.farmer_profile
    problem_text = profile.get("problem", t("card_not_specified"))
    followup_answers = profile.get("followup_answers", {})
    followup_answers["insurance_status"] = profile.get("insurance_status", "Not Sure")

    # ── Problem Summary Banner ──
    d_raw = profile.get('district', '')
    t_raw = profile.get('taluka', '')
    d_disp = get_localized_district(d_raw) if d_raw and d_raw != "-- Select --" else t('card_not_specified')
    t_disp = ("सर्व तालुके" if get_current_language() == "mr" else "All Talukas") if (not t_raw or t_raw == "All Talukas") else get_localized_taluka(t_raw)

    st.markdown(f"### {t('results_summary_title')}")
    st.info(
        f"**{t('summary_problem')}:** {problem_text}  \n"
        f"**{t('summary_district')}:** {d_disp} | "
        f"**{t('summary_taluka')}:** {t_disp}  \n"
        f"**{t('summary_crops')}:** {', '.join(profile.get('crops', [])) or t('card_not_specified')} | "
        f"**{t('summary_insurance')}:** {profile.get('insurance_status', 'Not Sure')}"
    )

    display_followups = {k: v for k, v in followup_answers.items() if k != "insurance_status"}
    if display_followups:
        details = [f"**{k.replace('_', ' ').title()}:** {v}" for k, v in display_followups.items()]
        st.markdown(f"**{t('summary_additional_details')}** " + " | ".join(details))

    st.divider()

    # ── Handle no-match case ─────────────────────────────────────────
    if not report.has_matches:
        st.warning(t("results_no_match_title"))

        if report.no_match_explanation:
            st.markdown(report.no_match_explanation)

        problem_idx = profile.get("problem_index", 9)
        st.markdown(f"#### {t('results_improve_title')}")

        if profile.get("district") in [None, "-- Select --", ""]:
            st.error(t("no_match_district_hint"))
        elif problem_idx in [0, 1, 2]:
            st.info(t("no_match_samples_hint"))
        elif problem_idx in [3]:
            st.info(t("no_match_bank_hint"))
        else:
            st.info(t("no_match_officer_hint"))

        st.markdown(f"#### {t('results_next_steps_title')}")
        for i, step in enumerate(report.suggested_next_steps, 1):
            st.markdown(f"{i}. {step}")
        return

    # ── Use ranked matches ────────────────────────────────────────────
    ranked = report.ranked_matches if report.ranked_matches else report.matches
    primary = ranked[0]
    alternatives = ranked[1:]

    # ── Primary Recommendation ───────────────────────────────────────
    render_primary_recommendation_card(
        match=primary,
        followup_answers=followup_answers,
        problem_text=problem_text,
    )

    # ── Alternative / Other Assistance ──────────────────────────────
    if alternatives:
        st.markdown(f"### {t('results_other_matches_title')}")
        is_are_text = t("alt_other_singular") if len(alternatives) == 1 else t("alt_other_plural", count=len(alternatives))
        st.caption(t("alt_other_measures_caption", is_are=is_are_text, count=len(alternatives)))
        for alt in alternatives:
            render_alternative_match_card(alt)


# ──────────────────────────────────────────────
# 7. MAIN CONTENT TABS (LOCALIZED)
# ──────────────────────────────────────────────
tab_recommend, tab_drought_relief, tab_ai_assistant, tab_documents, tab_knowledge_base = st.tabs([
    t("tab_farmer_assist"),
    t("tab_drought_explorer"),
    t("tab_ai_assistant"),
    t("tab_doc_readiness"),
    t("tab_db_explorer"),
])


# ─────────────── TAB 1: GUIDED STEP-BY-STEP QUESTIONNAIRE ───────────────
with tab_recommend:
    # ── Progressive Stepper Indicator ──
    render_stepper(st.session_state["wizard_step"])

    # ─────────────────────────────────────────────────────────────
    # STEP 1: LOCATION (DISTRICT & TALUKA)
    # ─────────────────────────────────────────────────────────────
    if st.session_state["wizard_step"] == 1:
        st.markdown(f'<span class="step-badge">{t("step1_badge")}</span>', unsafe_allow_html=True)
        st.markdown(f"### {t('step1_title')}")
        st.markdown(t("step1_desc"))

        col_loc1, col_loc2 = st.columns(2)
        with col_loc1:
            district_options = ["-- Select --"] + get_district_list()
            cur_dist = st.session_state.get("farmer_district", "-- Select --")
            dist_idx = district_options.index(cur_dist) if cur_dist in district_options else 0
            
            selected_district = st.selectbox(
                t("district_label"),
                options=district_options,
                index=dist_idx,
                help=t("district_help"),
                key="step1_district_select",
                format_func=lambda d: t("district_select_default") if d == "-- Select --" else get_localized_district(d),
            )
            st.session_state["farmer_district"] = selected_district

        with col_loc2:
            taluka_options = get_talukas_for_district(selected_district)
            cur_tal = st.session_state.get("farmer_taluka", "All Talukas")
            tal_idx = taluka_options.index(cur_tal) if cur_tal in taluka_options else 0
            
            selected_taluka = st.selectbox(
                t("taluka_label"),
                options=taluka_options,
                index=tal_idx,
                help=t("taluka_help"),
                key="step1_taluka_select",
                format_func=lambda tk: ("सर्व तालुके" if get_current_language() == "mr" else "All Talukas") if tk == "All Talukas" else get_localized_taluka(tk),
            )
            st.session_state["farmer_taluka"] = selected_taluka

        st.divider()
        col_s1_left, col_s1_right = st.columns([1, 1])
        with col_s1_right:
            if st.button(t("btn_continue"), use_container_width=True, type="primary", key="step1_continue_btn"):
                if selected_district in ["-- Select --", "", None]:
                    st.error(f"❌ {t('step1_err_district')}")
                else:
                    st.session_state["wizard_step"] = 2
                    st.rerun()
        with col_s1_left:
            if st.session_state.get("farmer_district") != "-- Select --":
                if st.button(t("btn_start_again"), use_container_width=True, key="step1_reset_btn"):
                    reset_questionnaire()
                    st.rerun()

    # ─────────────────────────────────────────────────────────────
    # STEP 2: FARMER'S PROBLEM (10 LARGE CLICKABLE CARDS)
    # ─────────────────────────────────────────────────────────────
    elif st.session_state["wizard_step"] == 2:
        # Location summary chip with edit action
        sel_d = st.session_state.get("farmer_district", "-- Select --")
        sel_t = st.session_state.get("farmer_taluka", "All Talukas")
        d_display = get_localized_district(sel_d) if sel_d != "-- Select --" else t("district_select_default")
        t_display = ("सर्व तालुके" if get_current_language() == "mr" else "All Talukas") if sel_t == "All Talukas" else get_localized_taluka(sel_t)

        col_sum_text, col_sum_btn = st.columns([3, 1])
        with col_sum_text:
            st.markdown(
                f'<div class="summary-pill-box">'
                f'<span class="summary-pill-text">📍 {t("summary_card_location")}: <b>{d_display} — {t_display}</b></span>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with col_sum_btn:
            if st.button(f"✏️ {t('btn_change_location')}", use_container_width=True, key="step2_change_loc"):
                st.session_state["wizard_step"] = 1
                st.rerun()

        st.markdown(f'<span class="step-badge">{t("step2_badge")}</span>', unsafe_allow_html=True)
        st.markdown(f"### {t('step2_title')}")
        st.markdown(t("step2_desc"))

        # Render 10 large clickable cards in a responsive 2-column grid
        cards = get_problem_cards()
        current_selected_prob = st.session_state.get("selected_problem_idx", 0)

        for row_i in range(0, len(cards), 2):
            col_c1, col_c2 = st.columns(2)

            # Left Card
            c1 = cards[row_i]
            with col_c1:
                is_sel_1 = (current_selected_prob == c1["id"])
                sel_cls_1 = " selected" if is_sel_1 else ""
                badge_1 = f'<span class="selected-badge-pill">{t("card_selected_badge")}</span>' if is_sel_1 else ""

                card_html_1 = (
                    f'<div class="problem-card-box{sel_cls_1}">'
                    f'<div class="problem-card-header">'
                    f'<div class="problem-card-icon">{c1["icon"]}</div>'
                    f'{badge_1}'
                    f'</div>'
                    f'<div class="problem-card-title">{c1["title"]}</div>'
                    f'<div class="problem-card-desc">{c1["desc"]}</div>'
                    f'</div>'
                )
                st.markdown(card_html_1, unsafe_allow_html=True)
                btn_text_1 = f"✓ {t('btn_selected')}" if is_sel_1 else t("btn_select_this")
                if st.button(btn_text_1, key=f"prob_card_btn_{c1['id']}", use_container_width=True, type="primary" if is_sel_1 else "secondary"):
                    handle_problem_change(c1["id"])
                    st.rerun()

            # Right Card (if present)
            if row_i + 1 < len(cards):
                c2 = cards[row_i + 1]
                with col_c2:
                    is_sel_2 = (current_selected_prob == c2["id"])
                    sel_cls_2 = " selected" if is_sel_2 else ""
                    badge_2 = f'<span class="selected-badge-pill">{t("card_selected_badge")}</span>' if is_sel_2 else ""

                    card_html_2 = (
                        f'<div class="problem-card-box{sel_cls_2}">'
                        f'<div class="problem-card-header">'
                        f'<div class="problem-card-icon">{c2["icon"]}</div>'
                        f'{badge_2}'
                        f'</div>'
                        f'<div class="problem-card-title">{c2["title"]}</div>'
                        f'<div class="problem-card-desc">{c2["desc"]}</div>'
                        f'</div>'
                    )
                    st.markdown(card_html_2, unsafe_allow_html=True)
                    btn_text_2 = f"✓ {t('btn_selected')}" if is_sel_2 else t("btn_select_this")
                    if st.button(btn_text_2, key=f"prob_card_btn_{c2['id']}", use_container_width=True, type="primary" if is_sel_2 else "secondary"):
                        handle_problem_change(c2["id"])
                        st.rerun()

        st.divider()
        col_s2_back, col_s2_reset, col_s2_cont = st.columns([1, 1, 1])
        with col_s2_back:
            if st.button(t("btn_back"), use_container_width=True, key="step2_back_btn"):
                st.session_state["wizard_step"] = 1
                st.rerun()
        with col_s2_reset:
            if st.button(t("btn_start_again"), use_container_width=True, key="step2_reset_btn"):
                reset_questionnaire()
                st.rerun()
        with col_s2_cont:
            if st.button(t("btn_continue"), use_container_width=True, type="primary", key="step2_cont_btn"):
                if st.session_state.get("selected_problem_idx") is None:
                    st.error(t("step2_err_problem"))
                else:
                    st.session_state["wizard_step"] = 3
                    st.rerun()

    # ─────────────────────────────────────────────────────────────
    # STEP 3: DETAILS (FOLLOW-UP QUESTIONS RELEVANT TO PROBLEM)
    # ─────────────────────────────────────────────────────────────
    elif st.session_state["wizard_step"] == 3:
        sel_d = st.session_state.get("farmer_district", "-- Select --")
        sel_t = st.session_state.get("farmer_taluka", "All Talukas")
        d_display = get_localized_district(sel_d) if sel_d != "-- Select --" else t("district_select_default")
        t_display = ("सर्व तालुके" if get_current_language() == "mr" else "All Talukas") if sel_t == "All Talukas" else get_localized_taluka(sel_t)
        current_prob_id = st.session_state.get("selected_problem_idx", 0)
        card_item = next((c for c in get_problem_cards() if c["id"] == current_prob_id), None)
        prob_name = card_item["title"] if card_item else f"Problem #{current_prob_id+1}"

        col_sum3_1, col_sum3_2 = st.columns(2)
        with col_sum3_1:
            st.markdown(
                f'<div class="summary-pill-box">'
                f'<span class="summary-pill-text">📍 {t("summary_card_location")}: <b>{d_display} — {t_display}</b></span>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with col_sum3_2:
            st.markdown(
                f'<div class="summary-pill-box">'
                f'<span class="summary-pill-text">🌾 {t("summary_card_problem")}: <b>{prob_name}</b></span>'
                f'</div>',
                unsafe_allow_html=True,
            )

        st.markdown(f'<span class="step-badge">{t("step3_badge")}</span>', unsafe_allow_html=True)
        st.markdown(f"### {t('step3_title')}")
        st.markdown(t("step3_desc"))

        # Follow-up answers mapping
        followup_answers = {}
        selected_crops: List[str] = []
        selected_insurance = "Not Sure"

        if current_prob_id == 0:
            # ── A. Drought or reduced crop yield ──
            st.markdown(f"#### {t('followup_crop_header')}")

            selected_crops = st.multiselect(
                t("followup_crops_label"),
                options=get_crop_list(),
                help=t("followup_crops_help"),
                key="drought_crops",
            )

            season_options = ["Kharif (monsoon)", "Rabi (winter)"]
            season = st.radio(
                t("followup_season_label"),
                options=season_options,
                format_func=lambda s: t("followup_season_kharif") if "Kharif" in s else t("followup_season_rabi"),
                key="drought_season",
                horizontal=True,
            )
            followup_answers["season"] = season

            loss_type_opts = [
                "-- Select --",
                "Crop drying / withering",
                "Reduced yield (partial loss)",
                "Near-total crop failure (>75% loss)",
            ]
            loss_type = st.selectbox(
                t("followup_loss_type_label"),
                options=loss_type_opts,
                format_func=lambda l: t("loss_type_select") if l == "-- Select --" else (
                    t("loss_type_drying") if "drying" in l else (
                        t("loss_type_reduced") if "Reduced" in l else t("loss_type_failure")
                    )
                ),
                key="drought_loss_type",
            )
            if loss_type != "-- Select --":
                followup_answers["loss_type"] = loss_type

            ins_opts = get_insurance_status_options()
            selected_insurance = st.radio(
                t("followup_insurance_label"),
                options=ins_opts,
                index=2,
                format_func=lambda v: ("होय (विमा आहे)" if v == "Yes" else ("नाही (विमा नाही)" if v == "No" else "माहित नाही")) if get_current_language() == "mr" else v,
                key="drought_insurance",
                horizontal=True,
            )

            reported_opts = ["Yes", "No", "Not yet"]
            loss_reported = st.radio(
                t("followup_loss_reported_label"),
                options=reported_opts,
                index=2,
                format_func=lambda r: ("होय (सूचना दिली)" if r == "Yes" else ("नाही" if r == "No" else "अद्याप नाही")) if get_current_language() == "mr" else r,
                key="drought_reported",
                horizontal=True,
            )
            followup_answers["loss_reported"] = loss_reported

            if selected_insurance == "Yes":
                claim_opts = ["Not filed yet", "Filed — Pending", "Rejected", "Settlement concern"]
                claim_status = st.selectbox(
                    t("followup_claim_status_label"),
                    options=claim_opts,
                    format_func=lambda c: (
                        t("claim_not_filed") if "Not filed" in c else (
                            t("claim_pending") if "Pending" in c else (
                                t("claim_rejected") if "Rejected" in c else t("claim_settlement")
                            )
                        )
                    ),
                    key="drought_claim",
                )
                followup_answers["claim_status"] = claim_status

        elif current_prob_id == 1:
            # ── B. Other crop damage ──
            st.markdown(f"#### {t('followup_damage_header')}")

            damage_causes = [
                "-- Select --",
                "Excessive rain / flooding",
                "Hailstorm",
                "Pest or disease outbreak",
                "Unseasonal weather",
                "Other",
            ]
            damage_cause = st.selectbox(
                t("damage_cause_label"),
                options=damage_causes,
                format_func=lambda c: t("loss_type_select") if c == "-- Select --" else (
                    t("damage_excess_rain") if "Excessive" in c else (
                        t("damage_hail") if "Hail" in c else (
                            t("damage_pest") if "Pest" in c else (
                                t("damage_unseasonal") if "Unseasonal" in c else t("damage_other")
                            )
                        )
                    )
                ),
                key="damage_cause",
            )
            if damage_cause != "-- Select --":
                followup_answers["damage_cause"] = damage_cause

            damage_date = st.text_input(
                t("damage_date_label"),
                key="damage_date",
            )
            if damage_date:
                followup_answers["damage_date"] = damage_date

            selected_crops = st.multiselect(
                t("followup_crops_label"),
                options=get_crop_list(),
                key="damage_crops",
            )

            ins_opts = get_insurance_status_options()
            selected_insurance = st.radio(
                t("followup_insurance_label"),
                options=ins_opts,
                index=2,
                format_func=lambda v: ("होय (विमा आहे)" if v == "Yes" else ("नाही (विमा नाही)" if v == "No" else "माहित नाही")) if get_current_language() == "mr" else v,
                key="damage_insurance",
                horizontal=True,
            )

            if selected_insurance == "Yes":
                claim_opts = ["Not filed yet", "Filed — Pending", "Rejected", "Settlement concern"]
                claim_status = st.selectbox(
                    t("followup_claim_status_label"),
                    options=claim_opts,
                    format_func=lambda c: (
                        t("claim_not_filed") if "Not filed" in c else (
                            t("claim_pending") if "Pending" in c else (
                                t("claim_rejected") if "Rejected" in c else t("claim_settlement")
                            )
                        )
                    ),
                    key="damage_claim",
                )
                followup_answers["claim_status"] = claim_status

        elif current_prob_id == 2:
            # ── C. Crop insurance issue ──
            st.markdown(f"#### {t('followup_insurance_header')}")

            ins_opts = get_insurance_status_options()
            selected_insurance = st.radio(
                t("followup_insurance_label"),
                options=ins_opts,
                index=2,
                format_func=lambda v: ("होय (विमा आहे)" if v == "Yes" else ("नाही (विमा नाही)" if v == "No" else "माहित नाही")) if get_current_language() == "mr" else v,
                key="ins_status",
                horizontal=True,
            )

            if selected_insurance == "Yes":
                loss_reported = st.radio(
                    t("followup_loss_reported_label"),
                    options=["Yes", "No"],
                    format_func=lambda r: ("होय" if r == "Yes" else "नाही") if get_current_language() == "mr" else r,
                    key="ins_reported",
                    horizontal=True,
                )
                followup_answers["loss_reported"] = loss_reported

                claim_opts = ["Not filed yet", "Filed — Pending", "Rejected", "Settlement concern"]
                claim_status = st.selectbox(
                    t("followup_claim_status_label"),
                    options=claim_opts,
                    format_func=lambda c: (
                        t("claim_not_filed") if "Not filed" in c else (
                            t("claim_pending") if "Pending" in c else (
                                t("claim_rejected") if "Rejected" in c else t("claim_settlement")
                            )
                        )
                    ),
                    key="ins_claim",
                )
                followup_answers["claim_status"] = claim_status
            elif selected_insurance == "No":
                st.info(
                    "विमा नसला तरीही तालुका दुष्काळग्रस्त जाहीर असल्यास SDRF/NDRF मदत मिळू शकते."
                    if get_current_language() == "mr" else
                    "If you do not have insurance, you may still be eligible for SDRF/NDRF relief if your taluka is declared drought-affected."
                )

            st.markdown(t("pmfby_helpline_note"))

        elif current_prob_id == 3:
            # ── D. Agricultural loan difficulty ──
            st.markdown(f"#### {t('followup_loan_header')}")

            loan_opts = ["Crop loan (KCC / short-term)", "Other agricultural loan (medium/long-term)"]
            loan_type = st.radio(
                t("loan_type_label"),
                options=loan_opts,
                format_func=lambda lt: t("loan_kcc") if "KCC" in lt else t("loan_other"),
                key="loan_type",
                horizontal=True,
            )
            followup_answers["loan_type"] = loan_type

            repay_opts = ["Due soon", "Overdue / defaulted", "Recovery notice received"]
            repayment_status = st.radio(
                t("loan_repayment_label"),
                options=repay_opts,
                format_func=lambda rs: (
                    t("loan_status_due") if "soon" in rs else (
                        t("loan_status_overdue") if "Overdue" in rs else t("loan_status_notice")
                    )
                ),
                key="repayment_status",
            )
            followup_answers["repayment_status"] = repayment_status

            help_opts = [
                "Repayment postponement / moratorium",
                "Loan restructuring (convert to medium-term)",
                "Information about available relief options",
            ]
            help_needed = st.radio(
                t("loan_help_label"),
                options=help_opts,
                format_func=lambda hn: (
                    t("loan_help_postpone") if "postponement" in hn else (
                        t("loan_help_restructure") if "restructuring" in hn else t("loan_help_info")
                    )
                ),
                key="loan_help",
            )
            followup_answers["help_needed"] = help_needed

            st.info(t("loan_disclaimer"))

        elif current_prob_id == 4:
            # ── E. Electricity and pump problems ──
            st.markdown(f"#### {t('followup_elec_header')}")

            elec_opts = [
                "Unpaid electricity bill",
                "Pump disconnected for non-payment",
                "New pump connection or repair problem",
                "Query about government electricity concession",
            ]
            elec_issue = st.radio(
                t("elec_issue_label"),
                options=elec_opts,
                format_func=lambda ei: (
                    t("elec_unpaid") if "Unpaid" in ei else (
                        t("elec_disconnected") if "disconnected" in ei else (
                            t("elec_new_conn") if "New" in ei else t("elec_concession")
                        )
                    )
                ),
                key="elec_issue",
            )
            followup_answers["electricity_issue"] = elec_issue
            st.markdown(t("msedcl_helpline_note"))

        elif current_prob_id == 5:
            # ── F. Drinking water shortage ──
            st.markdown(f"#### {t('followup_water_header')}")
            st.markdown(t("water_info"))
            st.info(t("water_hint"))

            water_need_opts = [
                "Emergency drinking water tanker supply to village",
                "Local borewell, well, or piped water scheme repair",
                "Both emergency tankers and source repairs",
            ]
            water_need = st.radio(
                t("water_need_label"),
                options=water_need_opts,
                format_func=lambda wn: (
                    t("water_need_tanker") if "tanker" in wn else (
                        t("water_need_repair") if "repair" in wn else t("water_need_both")
                    )
                ),
                key="water_need",
            )
            followup_answers["water_need"] = water_need

        elif current_prob_id == 6:
            # ── G. Fodder and livestock ──
            st.markdown(f"#### {t('followup_fodder_header')}")

            fodder_opts = ["Fodder for cattle", "Livestock health support", "Both"]
            fodder_need = st.radio(
                t("fodder_need_label"),
                options=fodder_opts,
                format_func=lambda fn: (
                    t("fodder_cattle") if fn == "Fodder for cattle" else (
                        t("fodder_health") if fn == "Livestock health support" else t("fodder_both")
                    )
                ),
                key="fodder_need",
                horizontal=True,
            )
            followup_answers["fodder_need"] = fodder_need

        elif current_prob_id == 7:
            # ── H. Water conservation / employment ──
            st.markdown(f"#### {t('followup_work_header')}")

            work_opts = [
                "Farm water conservation work (pond, CCT, etc.)",
                "Wage employment (MGNREGA)",
                "Both",
            ]
            work_type = st.radio(
                t("work_type_label"),
                options=work_opts,
                format_func=lambda wt: (
                    t("work_conservation") if "pond" in wt else (
                        t("work_mgnrega") if "MGNREGA" in wt else t("work_both")
                    )
                ),
                key="work_type",
            )
            followup_answers["work_type"] = work_type

        elif current_prob_id == 8:
            # ── I. Revenue / education ──
            st.markdown(f"#### {t('followup_rev_header')}")

            rev_opts = [
                "Land revenue / tax waiver",
                "School or college exam fee waiver",
                "Both",
            ]
            support_type = st.radio(
                t("rev_type_label"),
                options=rev_opts,
                format_func=lambda rt: (
                    t("rev_tax") if "revenue" in rt else (
                        t("rev_fees") if "exam" in rt else t("rev_both")
                    )
                ),
                key="support_type",
            )
            followup_answers["support_type"] = support_type

            ben_opts = ["Self", "Dependent family member (student)"]
            beneficiary = st.radio(
                t("rev_beneficiary_label"),
                options=ben_opts,
                format_func=lambda b: t("rev_self") if b == "Self" else t("rev_student"),
                key="beneficiary",
                horizontal=True,
            )
            followup_answers["beneficiary"] = beneficiary

        elif current_prob_id == 9:
            # ── J. Not sure ──
            st.markdown(f"#### {t('followup_not_sure_header')}")
            if get_current_language() == "mr":
                st.markdown(
                    "काळजी करू नका — उपलब्ध मदतीचा थोडक्यात आढावा खालीलप्रमाणे आहे:\n\n"
                    "१. **पीक विमा (PMFBY):** अधिसूचित नैसर्गिक आपत्तीत पिकांचे नुकसान झाल्यास भरपाई.\n"
                    "२. **दुष्काळ मदत निधी (SDRF/NDRF):** ३३% पेक्षा जास्त नुकसान झाल्यास थेट आर्थिक अनुदान.\n"
                    "३. **कृषी कर्ज पुनर्गठन:** चालू पीक कर्जाचे मध्यम मुदत कर्जात रूपांतर व १ वर्षाची स्थगिती.\n"
                    "४. **शेतीपंप वीज सवलत:** दुष्काळी भागात वीज बिलात सवलत व वीज जोडणी संरक्षण.\n"
                    "५. **टँकर पाणीपुरवठा:** टंचाईग्रस्त गावांमध्ये आपत्कालीन पिण्याचे पाणी.\n"
                    "६. **चारा छावण्या:** पशुधनासाठी मोफत चारा व पाण्याचे शासकीय छावणी केंद्र.\n"
                    "७. **मनरेगा रोजगार:** दुष्काळी तालुक्यांत १०० ऐवजी १५० दिवसांचा हक्काचा रोजगार.\n"
                    "८. **शेतसारा व परीक्षा फी माफी:** जमीन महसूल तहकुबी व विद्यार्थ्यांचे परीक्षा शुल्क माफ.\n\n"
                    "खालील **'संबंधित शासकीय योजना शोधा'** बटनावर क्लिक करा आणि आम्ही सर्व प्रवर्गांतून शोध घेऊ."
                )
            else:
                st.markdown(
                    "Don't worry — here is a quick overview of the types of help available:\n\n"
                    "1. **Crop Insurance (PMFBY):** Claim settlement for insured crop losses.\n"
                    "2. **Drought Input Subsidy (SDRF/NDRF):** Direct cash assistance for >33% crop loss.\n"
                    "3. **Loan Restructuring:** Conversion of crop loans to medium-term with moratorium.\n"
                    "4. **Electricity Concession:** Tariff relief and disconnection stay for farm pumps.\n"
                    "5. **Drinking Water Tankers:** Emergency water supply to scarcity villages.\n"
                    "6. **Fodder Camps:** Government-run cattle camps during severe drought.\n"
                    "7. **MGNREGA Employment:** 150 days of guaranteed wage work in drought talukas.\n"
                    "8. **Education / Revenue:** Exam fee waivers and land revenue suspension.\n\n"
                    "Click **Find Relevant Assistance** below and we will search all categories."
                )

        st.divider()
        col_s3_back, col_s3_reset, col_s3_find = st.columns([1, 1, 2])
        with col_s3_back:
            if st.button(t("btn_back"), use_container_width=True, key="step3_back_btn"):
                st.session_state["wizard_step"] = 2
                st.rerun()
        with col_s3_reset:
            if st.button(t("btn_start_again"), use_container_width=True, key="step3_reset_btn"):
                reset_questionnaire()
                st.rerun()
        with col_s3_find:
            if st.button(t("btn_find_assistance"), use_container_width=True, type="primary", key="step3_find_btn"):
                is_valid, validation_errors = validate_problem_inputs(
                    district=sel_d,
                    problem_index=current_prob_id,
                )
                if not is_valid:
                    for err in validation_errors:
                        st.error(f"❌ {err}")
                else:
                    with st.spinner(t("btn_searching")):
                        report: MatchingReport = match_by_problem(
                            problem_index=current_prob_id,
                            district=sel_d,
                            taluka=sel_t if sel_t != "All Talukas" else None,
                            crops=selected_crops,
                            insurance_status=selected_insurance,
                            followup_answers=followup_answers,
                            verified_only=verified_only_filter,
                            include_expired=include_expired_box,
                        )
                    st.session_state["matching_report"] = report
                    st.session_state["wizard_step"] = 4
                    st.rerun()

    # ─────────────────────────────────────────────────────────────
    # STEP 4: ASSISTANCE RESULTS (EXPLAINABLE MATCHES)
    # ─────────────────────────────────────────────────────────────
    elif st.session_state["wizard_step"] == 4:
        st.markdown(f'<span class="step-badge">{t("step4_badge")}</span>', unsafe_allow_html=True)
        st.markdown(f"### {t('step4_title')}")
        st.markdown(t("step4_desc"))

        report = st.session_state.get("matching_report")
        if report:
            render_problem_results(report)
        else:
            st.warning("No search results found. Please start again.")

        st.divider()
        col_s4_edit, col_s4_reset = st.columns([1, 1])
        with col_s4_edit:
            if st.button(t("btn_edit_details"), use_container_width=True, key="step4_edit_btn"):
                st.session_state["wizard_step"] = 3
                st.rerun()
        with col_s4_reset:
            if st.button(t("btn_start_again"), use_container_width=True, type="primary", key="step4_reset_btn"):
                reset_questionnaire()
                st.rerun()


# ─────────────── TAB 2: MAHARASHTRA DROUGHT RELIEF EXPLORER ───────────────
with tab_drought_relief:
    st.markdown(f"### {t('t2_header')}")
    st.markdown(t("t2_sub"))

    d_col1, d_col2, d_col3 = st.columns([2, 1, 1])
    with d_col1:
        relief_search = st.text_input(t("t2_search_label"), "")
    with d_col2:
        explorer_category = st.selectbox(
            t("t2_cat_filter"),
            options=["All Categories"] + DROUGHT_RELIEF_CATEGORIES,
            format_func=lambda c: t("t2_all_cats") if c == "All Categories" else get_localized_category(c),
            key="relief_tab_category",
        )
    with d_col3:
        explorer_status = st.selectbox(
            t("t2_status_filter"),
            options=["Active & Verified Only", "All (Include Samples & Expired)"],
            format_func=lambda s: t("t2_active_only") if s.startswith("Active") else t("t2_all_status"),
            key="relief_tab_status",
        )

    verified_only_exp = explorer_status.startswith("Active")
    include_expired_exp = not verified_only_exp

    relief_schemes = get_structured_schemes(
        category=explorer_category if explorer_category != "All Categories" else None,
        verified_only=verified_only_exp,
        include_expired=include_expired_exp,
    )

    if relief_search:
        relief_schemes = [
            s for s in relief_schemes
            if relief_search.lower() in s["scheme_name"].lower()
            or relief_search.lower() in s.get("purpose", "").lower()
            or relief_search.lower() in s.get("category", "").lower()
        ]

    st.write(t("displaying_relief_measures", count=len(relief_schemes)))

    for s in relief_schemes:
        is_ver = s.get("data_verified", False)
        status_lbl = t("tag_verified_short") if is_ver else t("tag_sample_short")
        if s.get("is_expired"):
            status_lbl += t("card_historical_tag")

        loc_s_name = get_localized_scheme_name(s['scheme_name'])
        loc_s_purp = get_localized_scheme_purpose(s['scheme_name'], s.get('purpose', ''))

        with st.expander(f"📌 [{get_localized_category(s.get('category', 'General'))}] {loc_s_name} — {status_lbl}"):
            if is_ver:
                st.success(
                    f"**{t('card_source_type')}:** `{s.get('source_type')}` | "
                    f"**{t('card_last_verified')}:** `{s.get('last_verified_date')}`  \n"
                    f"**{t('card_citation')}:** {s.get('verification_source')}"
                )
            else:
                st.warning(t("unverified_warning_card"))

            st.markdown(f"**{t('card_objective')}** {loc_s_purp}")
            st.markdown(f"**{t('card_eligible_talukas')}** `{s.get('eligible_talukas', t('card_all'))}` | **{t('card_effective_period')}** `{s.get('effective_period', t('card_active'))}`")
            
            st.markdown(f"#### {t('results_important_conditions')}:")
            for cond in s.get("eligibility_conditions", []):
                m_tag = t("rec_mandatory_tag") if cond.get("is_mandatory") else t("rec_conditional_tag")
                c_cat = get_localized_condition_category(cond.get('category', ''))
                c_txt = get_localized_condition_text(cond.get('condition_text', ''))
                st.markdown(f"- **[{m_tag}] {c_cat}:** {c_txt}")

            st.markdown(f"#### {t('results_documents_ready')}:")
            for doc in s.get("documents", []):
                d_name = get_localized_document_name(doc.get('document_name', ''))
                d_desc_txt = get_localized_document_desc(doc.get('description', ''))
                d_desc = f" ({d_desc_txt})" if d_desc_txt else ""
                st.markdown(f"- 📌 **{d_name}**{d_desc}")

            if s.get("official_url"):
                st.markdown(f"🔗 **{t('results_official_link')}:** [{s.get('official_url')}]({s.get('official_url')})")


# ─────────────── TAB 3: AI ASSISTANT (RAG) ───────────────
with tab_ai_assistant:
    st.markdown(f"### {t('t3_header')}")
    st.markdown(t("t3_sub"))

    from utils.rag_engine import generate_answer

    st.markdown(f"**{t('t3_suggested_label')}**")
    q_col1, q_col2, q_col3 = st.columns(3)

    clicked_query = None
    if q_col1.button(t("t3_q1"), use_container_width=True, key="rag_ex_q1"):
        clicked_query = "मला पीक कर्ज पुनर्गठन किंवा कर्जमाफी हवी आहे" if get_current_language() == "mr" else "I need crop loan restructuring or debt waiver"
    if q_col2.button(t("t3_q2"), use_container_width=True, key="rag_ex_q2"):
        clicked_query = "पीएमएफबीवाय (PMFBY) अंतर्गत ७२ तासांत पीक नुकसानीची पूर्वसूचना कशी द्यावी?" if get_current_language() == "mr" else "What is the 72-hour crop loss intimation deadline under PMFBY?"
    if q_col3.button(t("t3_q3"), use_container_width=True, key="rag_ex_q3"):
        clicked_query = "दुष्काळग्रस्त शेतीपंपांसाठी वीज बिलात काय सवलती मिळतात?" if get_current_language() == "mr" else "What electricity concessions exist for drought-affected pumps?"

    if clicked_query:
        st.session_state["rag_prompt_input"] = clicked_query

    user_query = st.text_input(
        t("t3_input_label"),
        value=st.session_state.get("rag_prompt_input", ""),
        placeholder=t("t3_input_placeholder"),
        key="rag_query_text_box",
    )

    ask_clicked = st.button(t("t3_btn_ask"), use_container_width=True, key="ask_assistant_btn", type="primary")

    query_to_execute = clicked_query if clicked_query else (user_query if ask_clicked else None)

    if query_to_execute is not None:
        if not query_to_execute.strip():
            st.warning(t("ai_input_warning"))
        else:
            with st.spinner(t("t3_spinner")):
                answer, sources = generate_answer(query_to_execute, lang=get_current_language())
                st.session_state["rag_last_query"] = query_to_execute
                st.session_state["rag_last_answer"] = answer
                st.session_state["rag_last_sources"] = sources

    if st.session_state.get("rag_last_answer"):
        st.markdown(f"#### {t('t3_answer_title')}")
        st.markdown(st.session_state["rag_last_answer"])

        if st.session_state.get("rag_last_sources"):
            st.markdown("---")
            st.markdown(f"#### {t('t3_sources_title')}")
            for title, link in st.session_state["rag_last_sources"]:
                st.markdown(f"- [{get_localized_scheme_name(title)}]({link})")


# ─────────────── TAB 4: DOCUMENT READINESS CHECKLIST ───────────────
with tab_documents:
    st.markdown(f"### {t('t4_header')}")
    st.markdown(t("t4_sub"))

    scheme_names_list = [s["scheme_name"] for s in all_schemes if s.get("data_verified")]
    selected_scheme_name = st.selectbox(
        t("t4_select_scheme"),
        options=scheme_names_list,
        format_func=lambda s: get_localized_scheme_name(s),
    )

    selected_scheme = next((s for s in all_schemes if s["scheme_name"] == selected_scheme_name), None)

    if selected_scheme:
        docs = selected_scheme.get("documents", [])
        if docs:
            total_docs = len(docs)
            ready_count = 0
            for doc in docs:
                state_key = f"doc_{selected_scheme['scheme_id']}_{doc['document_name']}"
                if st.session_state.get(state_key, False):
                    ready_count += 1

            progress_ratio = ready_count / total_docs if total_docs > 0 else 0.0
            st.progress(progress_ratio)
            col_stat1, col_stat2 = st.columns([2, 1])
            with col_stat1:
                st.caption(f"📊 **{t('t4_readiness_status')}** {ready_count} / {total_docs} ({int(progress_ratio * 100)}%)")
            with col_stat2:
                if ready_count == total_docs:
                    st.success(t("t4_complete_badge"))

            st.markdown("---")

            for doc in docs:
                doc_name = doc["document_name"]
                loc_doc_name = get_localized_document_name(doc_name)
                is_mandatory = doc.get("is_mandatory", False)
                mand_tag = t("rec_mandatory_tag") if is_mandatory else t("t4_doc_optional_tag")

                with st.expander(f"{mand_tag}: {loc_doc_name}", expanded=True):
                    doc_desc_loc = get_localized_document_desc(doc.get('description', ''))
                    if doc_desc_loc:
                        st.markdown(f"**{t('t4_doc_purpose')}** {doc_desc_loc}")

                    matched_guide = get_document_guidance(doc_name, get_current_language())
                    if matched_guide:
                        st.info(matched_guide)

                    state_key = f"doc_{selected_scheme['scheme_id']}_{doc_name}"
                    if state_key not in st.session_state:
                        st.session_state[state_key] = False

                    st.checkbox(f"✅ {loc_doc_name} ({t('t4_ready_checkbox_prefix')})", key=state_key)

            if ready_count == total_docs:
                st.success(t("t4_complete_badge"))
        else:
            loc_s_display = get_localized_scheme_name(selected_scheme_name)
            st.info(t("t4_no_docs", scheme_name=loc_s_display))


# ─────────────── TAB 5: KNOWLEDGE BASE EXPLORER ───────────────
with tab_knowledge_base:
    st.markdown(f"### {t('t5_header')}")
    st.markdown(t("t5_sub"))

    col_filter1, col_filter2 = st.columns([2, 1])
    with col_filter1:
        search_query = st.text_input(t("t5_search_label"), "", key="kb_search_input")
    with col_filter2:
        kb_category_filter = st.selectbox(
            t("t5_cat_filter"),
            options=["All Categories"] + DROUGHT_RELIEF_CATEGORIES,
            format_func=lambda c: t("t2_all_cats") if c == "All Categories" else get_localized_category(c),
            key="kb_filter_select",
        )

    kb_schemes = all_schemes
    if kb_category_filter != "All Categories":
        kb_schemes = [s for s in kb_schemes if s.get("category") == kb_category_filter]

    if search_query:
        kb_schemes = [
            s for s in kb_schemes
            if search_query.lower() in s["scheme_name"].lower()
            or search_query.lower() in s.get("purpose", "").lower()
            or search_query.lower() in s.get("category", "").lower()
        ]

    st.write(t("displaying_kb_records", count=len(kb_schemes)))

    for s in kb_schemes:
        is_ver = s.get("data_verified", False)
        status_lbl = t("tag_verified_gr") if is_ver else t("tag_prototype_sample")
        govt_text = t("rec_govt_suffix")
        loc_kb_name = get_localized_scheme_name(s['scheme_name'])
        loc_kb_purpose = get_localized_scheme_purpose(s['scheme_name'], s.get('purpose', ''))

        with st.expander(f"📌 {loc_kb_name} ({s.get('launched_by', 'Govt')} {govt_text}) — {status_lbl}"):
            if is_ver:
                st.success(
                    f"**{t('t2_cat_filter')}:** `{get_localized_category(s.get('category', 'General'))}` | "
                    f"**{t('card_verified_official_data')}** | {t('card_last_verified')} `{s.get('last_verified_date')}`  \n"
                    f"**{t('rec_source_label')}:** {s.get('verification_source')}"
                )
            else:
                st.warning(t("unverified_warning_card"))

            st.markdown(f"**{t('card_purpose')}** {loc_kb_purpose}")
            st.markdown(f"**{t('card_eligible_talukas')}** `{s.get('eligible_talukas', t('card_all'))}` | **{t('card_effective_period')}** `{s.get('effective_period', t('card_active'))}`")

            st.markdown(f"#### {t('results_important_conditions')}:")
            for cond in s.get("eligibility_conditions", []):
                mandatory_tag = t("rec_mandatory_tag") if cond.get("is_mandatory") else t("rec_conditional_tag")
                c_c = get_localized_condition_category(cond.get('category', ''))
                c_t = get_localized_condition_text(cond.get('condition_text', ''))
                st.markdown(f"- **[{mandatory_tag}] {c_c}:** {c_t}")

            st.markdown(f"#### {t('results_documents_ready')}:")
            for doc in s.get("documents", []):
                d_n = get_localized_document_name(doc.get('document_name', ''))
                d_d = get_localized_document_desc(doc.get('description', ''))
                doc_desc = f" ({d_d})" if d_d else ""
                st.markdown(f"- 📌 **{d_n}**{doc_desc}")

            if s.get("official_url"):
                st.markdown(f"🔗 **{t('results_official_link')}:** [{s.get('official_url')}]({s.get('official_url')})")


# ──────────────────────────────────────────────
# 8. OFFICIAL RESOURCES & HELPLINES
# ──────────────────────────────────────────────
st.divider()
st.header(t("resources_header"))

res_col1, res_col2 = st.columns(2)

with res_col1:
    st.markdown(f"#### {t('portals_title')}")
    st.markdown(
        """
        - [Government of Maharashtra Official Portal](https://maharashtra.gov.in)
        - [PMFBY Crop Insurance Portal](https://pmfby.gov.in)
        - [MSEDCL Agricultural Pump Portal](https://www.mahadiscom.in)
        - [PoCRA (Nanaji Deshmukh Krishi Sanjivani Prakalp)](https://pocra.maharashtra.gov.in)
        - [Maharashtra Employment Guarantee Scheme (EGS)](https://egs.maharashtra.gov.in)
        - [Mahabhulekh — Maharashtra Land Records (7/12)](https://bhulekh.mahabhumi.gov.in)
        - [Maharashtra Jeevan Pradhikaran Water Supply](https://mjp.maharashtra.gov.in)
        - [Animal Husbandry Department (Cattle Camps)](https://ahd.maharashtra.gov.in)
        """
    )

with res_col2:
    st.markdown(f"#### {t('helplines_title')}")
    st.markdown(
        f"""
        - **{t('kisan_call_center')}**
        - **{t('pmfby_helpline')}**
        - **{t('msedcl_helpline')}**
        - **{t('pmkisan_helpline')}**
        - **{t('cm_grievance')}**
        - **{t('helpline_local_office')}**
        """
    )


# ──────────────────────────────────────────────
# 9. FOOTER
# ──────────────────────────────────────────────
st.divider()
st.caption(t("footer_text"))
