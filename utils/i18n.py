"""
i18n.py — Internationalization and Localization Module for DroughtSahayak AI.

Provides English and Marathi translations for all UI components:
  - Welcome banner and feature highlights
  - Statutory disclaimers and metric summaries
  - Guided 4-step farmer questionnaire navigation
  - 10 Large interactive problem cards with icons and descriptions
  - Conditional follow-up questions
  - Results presentation cards and checklists
  - Official resources and helplines

Translations are strictly non-lossy and maintain session state across language toggles.
"""

from typing import Dict, List, Optional
import streamlit as st

# Language codes and display names
SUPPORTED_LANGUAGES = {
    "English": "en",
    "मराठी": "mr",
}

LANGUAGE_NAMES = {
    "en": "English",
    "mr": "मराठी",
}

# The 10 problem options translated to Marathi
MARATHI_PROBLEM_OPTIONS: List[str] = [
    "दुष्काळ किंवा अपुऱ्या पावसामुळे पिके सुकत आहेत किंवा उत्पादनात मोठी घट झाली आहे.",
    "अतिवृष्टी, गारपीट, कीड किंवा रोगांमुळे पिकांचे नुकसान झाले आहे.",
    "पीक विमा (PMFBY) क्लेम, भरपाई किंवा नुकसान नोंदणीबाबत समस्या आहे.",
    "पीक कर्ज किंवा शेती कर्ज परतफेड करण्यात अडचण येत आहे.",
    "शेतीपंपाचे वीज बिल, वीज जोडणी खंडित होणे किंवा वीज सवलतीची समस्या आहे.",
    "गावात किंवा शेतात पिण्याच्या पाण्याची तीव्र टंचाई आहे.",
    "जनावरांसाठी चारा टंचाई किंवा पशुधनाबाबत अडचण आहे.",
    "शेतातील जलसंधारण कामे (शेततळे, चर) किंवा मनरेगा रोजगार हवा आहे.",
    "शेतसारा माफी किंवा शाळा/महाविद्यालयीन परीक्षा शुल्क सवलत हवी आहे.",
    "इतर कोणतीही समस्या / मला खात्री नाही.",
]

# The 10 structured cards for the Step 2 visual grid
PROBLEM_CARD_DATA: List[Dict] = [
    {
        "id": 0,
        "icon": "🌾",
        "title_en": "Crop Loss Due to Drought",
        "title_mr": "दुष्काळामुळे पिकांचे नुकसान",
        "desc_en": "Crops drying, withering or yields sharply fallen due to rainfall deficit.",
        "desc_mr": "पावसाअभावी पिके सुकणे, करपणे किंवा उत्पादनात मोठी घट होणे.",
    },
    {
        "id": 1,
        "icon": "🌧️",
        "title_en": "Crop Damage from Other Causes",
        "title_mr": "इतर कारणांमुळे पिकांचे नुकसान",
        "desc_en": "Damage caused by excessive rain, flooding, hailstorm, or pest outbreak.",
        "desc_mr": "अतिवृष्टी, पूर, गारपीट किंवा कीड-रोगांमुळे झालेले नुकसान.",
    },
    {
        "id": 2,
        "icon": "🛡️",
        "title_en": "Crop Insurance Problem",
        "title_mr": "पीक विमा (PMFBY) समस्या",
        "desc_en": "Problems filing claim within 72 hours, pending survey or payout rejection.",
        "desc_mr": "७२ तासांत नुकसानीची पूर्वसूचना, प्रलंबित पंचनामा किंवा भरपाई न मिळणे.",
    },
    {
        "id": 3,
        "icon": "💰",
        "title_en": "Agricultural Loan Repayment",
        "title_mr": "शेती / पीक कर्ज परतफेडीत अडचण",
        "desc_en": "Difficulty repaying crop loans (KCC), need restructuring or recovery stay.",
        "desc_mr": "पीक कर्ज परतफेडीस मुदतवाढ, पुनर्गठन किंवा बँक वसुलीस स्थगिती हवी असणे.",
    },
    {
        "id": 4,
        "icon": "⚡",
        "title_en": "Electricity or Pump Problem",
        "title_mr": "शेतीपंप वीज बिल किंवा जोडणी समस्या",
        "desc_en": "Unpaid electricity bill arrears, pump disconnection, or power concession.",
        "desc_mr": "थकीत वीज बिल, खंडित वीज पुरवठा किंवा मुख्यमंत्री बळीराजा वीज सवलत.",
    },
    {
        "id": 5,
        "icon": "💧",
        "title_en": "Drinking-Water Shortage",
        "title_mr": "पिण्याच्या पाण्याची तीव्र टंचाई",
        "desc_en": "Severe village water scarcity, need emergency water tanker supply.",
        "desc_mr": "गावात पिण्याच्या पाण्याचे दुर्भिक्ष, आपत्कालीन टँकर सुरू करण्याची गरज.",
    },
    {
        "id": 6,
        "icon": "🐄",
        "title_en": "Fodder or Livestock Assistance",
        "title_mr": "जनावरांचा चारा किंवा पशुधन मदत",
        "desc_en": "Cattle fodder shortage, need government fodder camps or animal healthcare.",
        "desc_mr": "जनावरांसाठी चाऱ्याची टंचाई, शासकीय चारा छावण्या किंवा पशुवैद्यकीय मदत.",
    },
    {
        "id": 7,
        "icon": "🏗️",
        "title_en": "Water Conservation or Employment",
        "title_mr": "शेती जलसंधारण किंवा मनरेगा रोजगार",
        "desc_en": "Need farm ponds (Shet-tale), trenches, or 150 days MGNREGA wage employment.",
        "desc_mr": "शेततळे, सलग समपातळी चर किंवा दुष्काळी तालुक्यात १५० दिवस मनरेगा मजुरी.",
    },
    {
        "id": 8,
        "icon": "📚",
        "title_en": "Land Revenue or Education Relief",
        "title_mr": "शेतसारा माफी किंवा शैक्षणिक शुल्क सवलत",
        "desc_en": "Land revenue (Shetshara) suspension or school/college exam fee waivers.",
        "desc_mr": "जमीन महसूल तहकुबी किंवा दुष्काळग्रस्त भागातील परीक्षा शुल्क माफी.",
    },
    {
        "id": 9,
        "icon": "❓",
        "title_en": "Other Problem / Not Sure",
        "title_mr": "इतर समस्या / मला खात्री नाही",
        "desc_en": "Explore all available drought relief programs across Maharashtra.",
        "desc_mr": "महाराष्ट्र शासनाच्या सर्व दुष्काळ निवारण योजनांचा एकत्रित शोध घ्या.",
    },
]

# The 6 Drought Relief Categories translated to Marathi
MARATHI_CATEGORIES = {
    "Agricultural Loan Restructuring & Recovery Postponement": "कृषी कर्ज पुनर्गठन व कर्जवसुलीस स्थगिती",
    "Agricultural Pump Electricity Concessions": "कृषी पंप वीज सवलत व वीज जोडणी संरक्षण",
    "PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief": "पीक विमा (PMFBY), पंचनामा व SDRF/NDRF मदत",
    "Land Revenue & Education Concessions": "शेतसारा माफी व शैक्षणिक शुल्क सवलत",
    "MGNREGA & Water Conservation Works": "मनरेगा व शेती जलसंधारण कामे",
    "Fodder & Drinking-Water Assistance": "चारा छावण्या व आपत्कालीन टँकर पाणीपुरवठा",
}

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        # App Info & Brand
        "app_title": "🌾 Yojna Setu AI",
        "app_tagline": "An Agentic AI System for Farmer Relief & Government Scheme Assistance in Maharashtra",
        "app_badge": "Govt of Maharashtra Drought Relief Framework",
        "welcome_headline": "Welcome to Yojna Setu AI",
        "welcome_subheadline": "Transparent, explainable assistance connecting Maharashtra's drought-affected farmers with verified Government Resolutions (GRs).",
        "welcome_description": "Tell us about your farming distress. We evaluate official state circulars, departmental schemes, and relief measures to guide you step-by-step with zero false promises.",
        
        # Feature highlight cards
        "feature_1_title": "🎯 Explainable Matching",
        "feature_1_desc": "Rule-based matching explaining exactly WHY a scheme fits your taluka, crops, and distress.",
        "feature_2_title": "🤖 Grounded AI Assistant",
        "feature_2_desc": "Strictly grounded RAG assistant powered by official Government Resolutions with direct citations.",
        "feature_3_title": "📄 Document Checklist",
        "feature_3_desc": "Actionable 7/12, 8-A, and panchnama readiness tracker with 100% private, zero-retention inspection.",
        
        # Language Selector
        "select_language": "Language / भाषा",
        "lang_en": "English",
        "lang_mr": "मराठी",
        
        # Disclaimer Banner
        "disclaimer_title": "⚠️ Academic Student Prototype — Official Verification Notice",
        "disclaimer_body": "This platform assists with information discovery based on official Government Resolutions (GRs). It does NOT determine legal eligibility or disburse funds. Final decisions rest solely with your local Talathi, Tehsildar, or Agriculture Officer.",
        
        # Summary Metrics
        "metric_verified_measures": "Verified Relief Measures",
        "metric_verified_help": "Official active government schemes verified from state GRs",
        "metric_resolutions": "Government Resolutions (GRs)",
        "metric_resolutions_help": "Backed by central and state operational guidelines",
        "metric_categories": "Relief Categories",
        "metric_categories_help": "Covering loans, power, insurance, revenue, MGNREGA, and fodder",
        "metric_integrity": "Data Integrity Policy",
        "metric_integrity_val": "100% Verified",
        "metric_integrity_help": "Strict verification policy: unverified drafts permanently isolated",
        
        # Sidebar Location & Settings
        "sidebar_location_header": "📍 Your Farm Location",
        "sidebar_location_desc": "Select where your farmland is located.\n\n🔒 **Privacy:** We never collect Aadhaar numbers, bank passwords, or sensitive personal data.",
        "district_label": "📍 District (Maharashtra)",
        "district_help": "Select the district where your farmland is located.",
        "district_select_default": "-- Select District --",
        "taluka_label": "🏘️ Taluka / Tehsil",
        "taluka_help": "Select your taluka for specific drought circle notifications.",
        "trust_guarantee_title": "🛡️ Trust Guarantee",
        "trust_guarantee_text": "Only verified, active Government Schemes are prioritized. Expired or unverified records are clearly flagged.",
        "system_status_header": "🔌 System & AI Status",
        "gemini_ready": "⚡ Groq AI (LPU Ultra-Fast): Ready",
        "gemini_fallback": "ℹ️ Groq AI: Fallback Mode (No API key)",
        "chroma_ready": "📚 ChromaDB: Ready",
        "chroma_missing": "❌ ChromaDB: Missing",
        "api_key_expander": "🔑 Configure Groq API Key",
        "api_key_desc": "To enable ultra-fast AI Scheme Answers and Multimodal Document Inspection, enter your Groq API key (console.groq.com):",
        "api_key_label": "Groq API Key (gsk_...):",
        "api_key_help": "Stored locally only in .env. Never sent to third parties.",
        "save_env_btn": "💾 Save to .env",
        "saved_env_msg": "Saved to .env successfully!",
        
        # Main Navigation Tabs
        "tab_farmer_assist": "🎯 Farmer Assistance",
        "tab_drought_explorer": "🌾 Maharashtra Drought Relief Explorer",
        "tab_ai_assistant": "🤖 AI Assistant (RAG)",
        "tab_doc_readiness": "📄 Document Readiness & AI Inspector",
        "tab_db_explorer": "📖 All Schemes Database",
        
        # Stepper & Navigation Buttons
        "stepper_location": "Location",
        "stepper_problem": "Problem",
        "stepper_details": "Details",
        "stepper_assistance": "Assistance",
        "btn_continue": "Continue ➡️",
        "btn_back": "⬅️ Back",
        "btn_start_again": "🔄 Start Again",
        "btn_edit_details": "✏️ Modify Answers",
        "btn_change_location": "✏️ Change Location",
        "btn_change_problem": "✏️ Change Problem",
        "btn_selected": "Selected",
        "btn_select_this": "Select This Distress",
        "card_selected_badge": "✅ Selected",
        "summary_card_location": "📍 Selected Location",
        "summary_card_problem": "🌾 Selected Problem",
        
        # Step 1: Location
        "step1_badge": "Step 1 of 4: Farmland Location",
        "step1_title": "📍 Where is your farmland located?",
        "step1_desc": "Select your district and taluka. Official drought notifications, declarations, and circulars are applied at the taluka level.",
        "step1_err_district": "Please select your district before continuing.",
        
        # Step 2: Problem
        "step2_badge": "Step 2 of 4: Primary Distress",
        "step2_title": "🌾 What primary problem are you facing with your farm?",
        "step2_desc": "Click on the card below that best describes your situation. We will ask only relevant follow-up questions.",
        "step2_err_problem": "Please select a distress card above before continuing.",
        "q1_header": "🤝 What problem are you facing with your farm?",
        "q1_sub": "Select the option that best describes your situation. We will ask only the relevant follow-up questions and find assistance.",
        "q1_radio_label": "Select your problem:",
        
        # Step 3: Details Follow-ups
        "step3_badge": "Step 3 of 4: Relevant Follow-up Questions",
        "step3_title": "📋 Tell us more about your situation",
        "step3_desc": "Provide a few specific details to help us identify exact eligibility, intimation windows, and mandatory documents.",
        
        "followup_crop_header": "🌾 Tell us more about your crop situation",
        "followup_crops_label": "Which crops are affected?",
        "followup_crops_help": "Select one or more crops sown this season.",
        "followup_season_label": "Current agricultural season:",
        "followup_season_kharif": "Kharif (monsoon)",
        "followup_season_rabi": "Rabi (winter)",
        "followup_loss_type_label": "What is the nature of your crop loss?",
        "loss_type_select": "-- Select --",
        "loss_type_drying": "Crop drying / withering",
        "loss_type_reduced": "Reduced yield (partial loss)",
        "loss_type_failure": "Near-total crop failure (>75% loss)",
        "followup_insurance_label": "Do you have crop insurance (e.g. PMFBY)?",
        "followup_loss_reported_label": "Have you reported the crop loss to any authority (within 72 hrs)?",
        "followup_claim_status_label": "What is your insurance claim status?",
        "claim_not_filed": "Not filed yet",
        "claim_pending": "Filed — Pending survey",
        "claim_rejected": "Rejected",
        "claim_settlement": "Settlement / payout concern",
        
        "followup_damage_header": "🌧️ Tell us about the crop damage",
        "damage_cause_label": "What caused the damage?",
        "damage_excess_rain": "Excessive rain / flooding",
        "damage_hail": "Hailstorm (Garpit)",
        "damage_pest": "Pest or disease outbreak",
        "damage_unseasonal": "Unseasonal weather (Avakali paus)",
        "damage_other": "Other natural calamity",
        "damage_date_label": "Approximate date of damage (e.g. Oct 2026):",
        
        "followup_insurance_header": "🛡️ Crop Insurance Details",
        "pmfby_helpline_note": "📞 **PMFBY Helpline:** 1800-200-7710 (Toll-Free)  \n📱 **Crop Insurance App:** Available on Google Play Store for loss reporting.",
        
        "followup_loan_header": "💰 Agricultural Loan Details",
        "loan_type_label": "What type of loan do you hold?",
        "loan_kcc": "Crop loan (KCC / short-term)",
        "loan_other": "Other agricultural loan (term loan / machinery)",
        "loan_repayment_label": "Current repayment status:",
        "loan_status_due": "Due soon",
        "loan_status_overdue": "Overdue / defaulted",
        "loan_status_notice": "Recovery notice received",
        "loan_help_label": "What help are you looking for?",
        "loan_help_postpone": "Repayment postponement / 1-year moratorium",
        "loan_help_restructure": "Loan restructuring (short-term to medium-term)",
        "loan_help_info": "Information about available GR relief",
        "loan_disclaimer": "⚠️ Loan restructuring, interest waivers, and recovery stays depend on official State Level Bankers' Committee (SLBC) and Government Resolutions. This tool outlines possible relief — it cannot cancel debt directly.",
        
        "followup_elec_header": "⚡ Electricity & Agricultural Pump Details",
        "elec_issue_label": "What is the issue with your agricultural pump?",
        "elec_unpaid": "Unpaid electricity bill arrears",
        "elec_disconnected": "Pump disconnected for non-payment",
        "elec_new_conn": "New pump connection or transformer delay",
        "elec_concession": "Query about Mukhyamantri Baliraja Vij Savlat Yojana concession",
        "msedcl_helpline_note": "📞 **MSEDCL Farmer Helpline:** 1800-212-3435 / 1800-233-3435 (Toll-Free)",
        
        "followup_water_header": "💧 Drinking Water Shortage Details",
        "water_info": "Drinking water supply during drought is managed by the District Collector based on Gram Panchayat scarcity proposals and groundwater surveys.",
        "water_hint": "Ensure your district and taluka are selected in the sidebar to check if your circle qualifies for emergency tanker supply.",
        "water_need_label": "What specific water assistance is required?",
        "water_need_tanker": "Emergency drinking water tanker supply to village",
        "water_need_repair": "Local borewell, well, or piped water scheme repair",
        "water_need_both": "Both emergency tankers and source repairs",
        
        "followup_fodder_header": "🐄 Fodder & Livestock Assistance Details",
        "fodder_need_label": "What assistance do you require for livestock?",
        "fodder_cattle": "Fodder for cattle / Chara छावणी",
        "fodder_health": "Livestock health & vaccination support",
        "fodder_both": "Both fodder and animal healthcare",
        
        "followup_work_header": "🏗️ Water Conservation & Employment Details",
        "work_type_label": "What type of support are you seeking?",
        "work_conservation": "Farm water conservation (Shet-tale, CCT trenches)",
        "work_mgnrega": "Guaranteed wage employment (MGNREGA 150 days)",
        "work_both": "Both farm works and wage employment",
        
        "followup_rev_header": "📚 Land Revenue & Education Fee Concessions",
        "rev_type_label": "What type of concession is needed?",
        "rev_tax": "Land revenue (Shetshara) suspension",
        "rev_fees": "School / College examination fee waiver",
        "rev_both": "Both land revenue and education fee waiver",
        "rev_beneficiary_label": "Who is the primary beneficiary?",
        "rev_self": "Self (Farmer)",
        "rev_student": "Dependent family member / student",
        
        "followup_not_sure_header": "ℹ️ Comprehensive Drought Relief Overview",
        
        # Step 4: Assistance Results
        "step4_badge": "Step 4 of 4: Scheme Matching Results",
        "step4_title": "🎯 Potentially Relevant Government Assistance",
        "step4_desc": "Evaluated strictly against verified Government Resolutions with explainable matching reasoning.",
        
        # Progress & Action Button
        "progress_label": "Information Readiness Progress:",
        "btn_find_assistance": "🔍 Find Relevant Government Assistance",
        "btn_searching": "Searching verified government measures...",
        "initial_guidance": "👆 Select your distress situation above, answer the quick follow-up questions, then click **'Find Relevant Government Assistance'**.",
        
        # Results Section
        "results_summary_title": "📋 Your Problem Summary",
        "results_no_match_title": "⚠️ No suitable assistance measures found for your exact current inputs.",
        "results_improve_title": "🔄 To improve results, consider:",
        "results_next_steps_title": "🧭 Recommended Action Steps",
        "results_best_match_tag": "✅ Best Supported Match to Investigate",
        "results_other_matches_title": "🔍 Explore Other Potentially Relevant Assistance",
        "results_why_matched": "💡 Why This Scheme Matched Your Profile",
        "results_eligibility_status": "📊 Your Current Eligibility-Check Status",
        "results_important_conditions": "📋 Official Eligibility Conditions (This Scheme Only)",
        "results_action_steps": "✅ What You Should Do Next",
        "results_documents_ready": "📁 Documents to Keep Ready (This Scheme Only)",
        "results_official_link": "🔗 Official Information & Application Portal",
        "results_source_info": "📰 Official Source & Gazette Verification",
        
        # Tab 2 Explorer
        "t2_header": "🌾 Maharashtra Government Drought Relief Measures",
        "t2_sub": "Explore verified Government Resolutions (GRs), departmental notifications, and assistance programs organized under the Six Official Relief Categories.",
        "t2_search_label": "🔍 Search relief measures by keyword (e.g., 'loan', 'electricity', 'fodder', 'MGNREGA'):",
        "t2_cat_filter": "Filter by Relief Category",
        "t2_all_cats": "All Categories",
        "t2_status_filter": "Status Filter",
        "t2_active_only": "Active & Verified Only",
        "t2_all_status": "All (Include Samples & Expired)",
        
        # Tab 3 RAG Assistant
        "t3_header": "🤖 Yojna Setu Grounded AI Assistant",
        "t3_sub": "Ask questions about Maharashtra drought relief schemes, eligibility conditions, intimation deadlines, or required documents. Answers are strictly synthesized from verified scheme records.",
        "t3_suggested_label": "Suggested Questions for Farmers:",
        "t3_q1": "💳 I need crop loan restructuring / waiver",
        "t3_q2": "⏱️ 72-hour crop loss intimation deadline",
        "t3_q3": "⚡ Agricultural pump power concessions",
        "t3_input_label": "Enter your question in English or Marathi:",
        "t3_input_placeholder": "e.g., How to apply for PMFBY crop loss compensation within 72 hours?",
        "t3_btn_ask": "Ask AI Assistant",
        "t3_spinner": "Retrieving verified facts and generating answer...",
        "t3_answer_title": "💡 Grounded Answer:",
        "t3_sources_title": "🔗 Verified Sources & Government Citations:",
        
        # Tab 4 Document Readiness
        "t4_header": "📋 Farmer Document Readiness Checklist",
        "t4_sub": "Check which official documents you have ready before visiting your Talathi, Tehsil office, or Bank branch.\n\n🔒 **Privacy Guarantee:** You do not need to upload sensitive documents. Keep your physical certificates safely with you and use this checklist to ensure complete readiness.",
        "t4_select_scheme": "Select Scheme to review document requirements:",
        "t4_readiness_status": "Readiness Status:",
        "t4_complete_badge": "🎉 100% Ready to Apply! You have all required documents for this scheme.",
        "t4_ready_checkbox_prefix": "I have this document ready",
        
        # Tab 5 Database Explorer
        "t5_header": "📖 Master Scheme Knowledge Base Explorer",
        "t5_sub": "Browse all registered schemes in the relational database. Review verified operational rules, document checklists, and official gazette citations.",
        "t5_search_label": "🔍 Search schemes by name or keywords:",
        "t5_cat_filter": "Filter by Drought Relief Category",
        
        # Resources & Helplines
        "resources_header": "📚 Official Portals & Emergency Helplines",
        "portals_title": "🏛️ Verified Government Portals",
        "helplines_title": "📞 Official Farmer Helplines",
        "kisan_call_center": "Kisan Call Centre (Nationwide): 1800-180-1551 (Toll-Free, 6 AM to 10 PM)",
        "pmfby_helpline": "PMFBY Crop Insurance Toll-Free: 1800-200-7710",
        "msedcl_helpline": "MSEDCL Electricity Toll-Free: 1800-212-3435 / 1800-233-3435",
        "pmkisan_helpline": "PM-KISAN Helpline: 155261 / 011-24300606",
        "cm_grievance": "Maharashtra CM Grievance Cell: 1800-120-8040",
        
        # Recommendation & Match Card Labels
        "rec_status_verified": "Potentially relevant assistance — needs official confirmation",
        "rec_status_expired": "This record is from a previous period. Confirm if reactivated.",
        "rec_status_unverified": "Unverified prototype sample. Confirm with local Tehsil office.",
        "rec_badge_expired": "⌛ Historical / Expired Record",
        "rec_badge_unverified": "⚠️ Unverified Sample — Needs Official Confirmation",
        "rec_help_with": "What it may help with:",
        "rec_your_problem": "Your problem:",
        "rec_general_match": "General match based on open statewide criteria.",
        "rec_elig_disclaimer": "These groups are based on your answers. None of these is an official eligibility decision.",
        "rec_confirmed_answers": "Confirmed from answers",
        "rec_need_confirm": "Need to confirm",
        "rec_possible_issues": "Possible issues",
        "rec_confirmed_expander": "✅ Confirmed from your answers ({count})",
        "rec_need_confirm_expander": "❓ Need to confirm ({count})",
        "rec_possible_issues_expander": "⚠️ Possible issues ({count})",
        "rec_need_confirm_caption": "These require an official check or unanswered question — do not assume satisfied.",
        "rec_possible_issues_caption": "Based on your answers, these conditions may not be met.",
        "rec_conditions_caption": "All conditions below belong to '{scheme_name}' only. No conditions from other schemes are shown here.",
        "rec_no_conditions": "No specific conditions documented. Check official scheme guidelines.",
        "rec_mandatory_tag": "🔴 Mandatory",
        "rec_conditional_tag": "🔵 Conditional",
        "rec_doc_mandatory": "📌 Mandatory",
        "rec_doc_conditional": "ℹ️ Conditional",
        "rec_doc_caption": "Documents listed below are from '{scheme_name}' only. Requirements marked 'Conditional' depend on your specific situation.",
        "rec_no_docs": "No specific document requirements documented. Check official scheme guidelines.",
        "rec_no_url": "No specific official URL available. Visit maharashtra.gov.in for scheme notifications.",
        "rec_status_label": "Status",
        "rec_source_label": "Source",
        "rec_last_verified_label": "Last-Verified Date",
        "rec_source_type_label": "Source Type",
        "rec_verified_source_tag": "✅ Verified Official Source",
        "rec_unverified_source_tag": "⚠️ Unverified / Prototype",
        "rec_govt_suffix": "Government",

        # Action Steps (PMFBY, SDRF, Loan, Electricity, Fodder, MGNREGA, Default)
        "step_pmfby_1": "Check your bank passbook or KCC loan account to see if PMFBY premium was deducted.",
        "step_pmfby_2": "If insured, report crop loss within 72 hours via the Crop Insurance App or at a CSC centre.",
        "step_pmfby_3": "Contact your Talathi to request the joint crop loss survey (panchnama).",
        "step_pmfby_4": "Track your claim status at pmfby.gov.in or call 1800-200-7710.",

        "step_sdrf_1": "Confirm that your taluka is officially declared drought-affected (check latest GR at maharashtra.gov.in).",
        "step_sdrf_2": "Submit application to your Talathi with 7/12 extract and Aadhaar.",
        "step_sdrf_3": "Ensure the joint Talathi panchnama certifies >33% crop loss.",
        "step_sdrf_4": "Follow up at your Circle Officer or Tehsildar office for the assessment order.",

        "step_loan_1": "Visit your lending bank branch (commercial bank, RRB, or DCCB) with your loan documents.",
        "step_loan_2": "Submit a written request for loan restructuring or recovery stay.",
        "step_loan_3": "Ask the branch manager about the applicable Government Resolution for debt relief.",
        "step_loan_4": "Do not wait — early application improves outcomes before legal recovery action begins.",

        "step_elec_1": "Keep your MSEDCL 12-digit agricultural consumer number ready.",
        "step_elec_2": "Visit your nearest MSEDCL sub-division office for bill regularization.",
        "step_elec_3": "Call MSEDCL toll-free: 1800-212-3435 for disconnection or billing queries.",
        "step_elec_4": "Ask about the applicable electricity tariff concession GR for agricultural pumps.",

        "step_fodder_1": "Contact your Gram Panchayat or Gram Sevak to register your need.",
        "step_fodder_2": "Report shortage to your Taluka Agriculture Officer or District Collector's office.",
        "step_fodder_3": "Check if your area is covered under the District Emergency Plan for water tanker supply.",
        "step_fodder_4": "For fodder camps, contact the Animal Husbandry Department (ahd.maharashtra.gov.in).",

        "step_mgnrega_1": "Ensure your household has an active MGNREGA job card from your Gram Panchayat.",
        "step_mgnrega_2": "Demand work in writing at your Gram Panchayat — you are entitled within 15 days.",
        "step_mgnrega_3": "Check nrega.nic.in for your area's available works and pending wages.",

        "step_default_1": "Contact your local Talathi, Gram Sevak, or Taluka Agriculture Officer (TAO).",
        "step_default_2": "Gather mandatory documents listed in the section below.",
        "step_default_3": "Apply through the official portal link listed below.",
        "step_default_4": "Do not rely on intermediaries — always apply through official channels.",

        # Summary Banner & Result Details
        "summary_problem": "Problem",
        "summary_district": "District",
        "summary_taluka": "Taluka",
        "summary_crops": "Crops",
        "summary_insurance": "Insurance",
        "summary_additional_details": "Additional details:",
        "alt_other_measures_caption": "There {is_are} {count} other potentially relevant measure(s). The primary recommendation above is the best-supported match.",
        "no_match_district_hint": "👉 **Please select your district** in the sidebar. Many schemes are location-specific.",
        "no_match_samples_hint": "👉 **Enable 'Include Unverified Prototype Samples'** in Advanced Settings to see all possible measures, including those not yet fully verified.",
        "no_match_bank_hint": "👉 Visit your **lending bank branch** directly — loan restructuring is handled at the branch level and may not require a formal government portal application.",
        "no_match_officer_hint": "👉 Check with your local Talathi or Agriculture Officer for ad-hoc circle declarations.",

        # Card common labels
        "displaying_relief_measures": "Displaying **{count}** Relief Measures:",
        "displaying_kb_records": "Displaying **{count}** scheme records:",
        "tag_verified_gr": "✅ Verified Official GR / Portal",
        "tag_prototype_sample": "⚠️ Unverified Prototype Sample",
        "tag_verified_short": "✅ Verified",
        "tag_sample_short": "⚠️ Sample",
        "unverified_warning_card": "⚠️ Unverified sample prototype data. Check details at your local Tehsil office.",
        "card_purpose_objective": "🎯 Purpose & Relief Objectives:",
        "card_objective": "🎯 Objective:",
        "card_purpose": "🎯 Purpose:",
        "card_eligible_talukas": "📍 Eligible Talukas:",
        "card_effective_period": "⏱️ Effective Period:",
        "card_assistance_type": "Assistance Type:",
        "card_insurance_prereq": "Crop Insurance Prerequisite:",
        "card_eligible_districts": "Eligible Districts:",
        "card_eligible_crops": "Eligible Crops:",
        "card_source_type": "Source Type:",
        "card_last_verified": "Last-Verified:",
        "card_citation": "Citation:",
        "card_yes": "Yes",
        "card_no": "No",
        "card_all": "All",
        "card_active": "Active",
        "card_not_specified": "Not specified",
        "card_unknown": "Unknown",
        "card_general": "General",
        "card_historical_tag": " (⌛ Expired/Historical)",
        "card_verified_official_data": "Verified Official Data",

        # Tab 4 Document Readiness
        "t4_doc_optional_tag": "🔵 Optional",
        "t4_doc_purpose": "Purpose:",
        "t4_no_docs": "No specific documents listed for {scheme_name}.",

        # Helplines Local
        "helpline_local_office": "Local Office: Visit your Gram Panchayat, Talathi Saja, or Taluka Agriculture Office (TAO).",
        "ai_input_warning": "Please enter a question / कृपया प्रश्न प्रविष्ट करा.",
        
        # Footer
        "footer_text": "Yojna Setu AI — Maharashtra Farmer Relief System | Artificial Intelligence & Data Science Engineering Prototype. Strictly non-commercial and adheres to verified Government Resolutions.",
    },
    
    "mr": {
        # App Info & Brand
        "app_title": "🌾 योजना सेतू AI",
        "app_tagline": "महाराष्ट्रातील दुष्काळग्रस्त शेतकऱ्यांसाठी शासकीय योजना व मदत मार्गदर्शन प्रणाली",
        "app_badge": "महाराष्ट्र शासन दुष्काळ निवारण अधिकृत आराखडा",
        "welcome_headline": "योजना सेतू AI मध्ये आपले स्वागत आहे",
        "welcome_subheadline": "महाराष्ट्रातील शेतकऱ्यांसाठी अधिकृत शासन निर्णय (GR) व शासकीय योजनांची पारदर्शक आणि खात्रीशीर माहिती.",
        "welcome_description": "आपल्या शेतीतील अडचणी किंवा दुष्काळी समस्येची नोंद करा. आम्ही अधिकृत शासन निर्णय व नियमांनुसार आपल्यासाठी उपयुक्त शासकीय मदतीची अचूक माहिती देऊ. (कोणतीही खोटी आश्वासने नाहीत).",
        
        # Feature highlight cards
        "feature_1_title": "🎯 पारदर्शक योजना निवड",
        "feature_1_desc": "आपला तालुका, पीक आणि समस्या यानुसार ही योजना कशी लागू होते याचे स्पष्ट कारण समजून घ्या.",
        "feature_2_title": "🤖 अधिकृत एआय सहाय्यक",
        "feature_2_desc": "केवळ अधिकृत शासन निर्णय आणि परिपत्रकांवर आधारित अचूक उत्तरे देणारा RAG कृत्रिम बुद्धिमत्ता सहाय्यक.",
        "feature_3_title": "📄 कागदपत्रे तपासणी",
        "feature_3_desc": "७/१२, ८-अ, पंचनामा यांसारख्या आवश्यक कागदपत्रांची संपूर्ण तयारी करा. १००% गोपनीय आणि सुरक्षित.",
        
        # Language Selector
        "select_language": "भाषा / Language",
        "lang_en": "English",
        "lang_mr": "मराठी",
        
        # Disclaimer Banner
        "disclaimer_title": "⚠️ शैक्षणिक विद्यार्थी प्रकल्प — अधिकृत पडताळणी सूचना",
        "disclaimer_body": "हे व्यासपीठ केवळ अधिकृत शासन निर्णय (GR) समजून घेण्यासाठी तयार केले आहे. हा कोणताही अधिकृत सरकारी निर्णय नाही. योजनेचा अंतिम लाभ मिळवण्यासाठी स्थानिक तलाठी, कृषी सहाय्यक किंवा तहसील कार्यालयात प्रत्यक्ष संपर्क साधा.",
        
        # Summary Metrics
        "metric_verified_measures": "पडताळणी केलेल्या योजना",
        "metric_verified_help": "शासकीय नियमांनुसार सक्रिय व अधिकृत योजना",
        "metric_resolutions": "अधिकृत शासन निर्णय (GR)",
        "metric_resolutions_help": "केंद्र व राज्य शासनाच्या मार्गदर्शक तत्त्वांवर आधारित",
        "metric_categories": "मदत प्रवर्ग",
        "metric_categories_help": "कर्ज, वीज, पीक विमा, शेतसारा, मनरेगा आणि चारा या ६ प्रवर्गांचा समावेश",
        "metric_integrity": "माहिती अचूकता हमी",
        "metric_integrity_val": "१००% अधिकृत",
        "metric_integrity_help": "केवळ पडताळणी केलेले अधिकृत नियमच दाखवले जातात",
        
        # Sidebar Location & Settings
        "sidebar_location_header": "📍 तुमची शेतजमीन / स्थान",
        "sidebar_location_desc": "तुमची जमीन ज्या भागात आहे तो जिल्हा व तालुका निवडा.\n\n🔒 **गोपनीयता:** आम्ही कोणताही आधार क्रमांक, बँक पासवर्ड किंवा वैयक्तिक गोपनीय माहिती गोळा करत नाही.",
        "district_label": "📍 जिल्हा (महाराष्ट्र)",
        "district_help": "आपली शेती ज्या जिल्ह्यात आहे तो जिल्हा निवडा.",
        "district_select_default": "-- जिल्हा निवडा --",
        "taluka_label": "🏘️ तालुका / तहसील",
        "taluka_help": "दुष्काळ जाहीर महसूल मंडळ पाहण्यासाठी तालुका निवडा.",
        "trust_guarantee_title": "🛡️ विश्वासार्हता हमी",
        "trust_guarantee_text": "केवळ अधिकृत व सक्रिय शासकीय योजनाच दाखवल्या जातात. जुनी किंवा अपूर्ण माहिती स्पष्टपणे वेगळी केली जाते.",
        "system_status_header": "🔌 प्रणाली व AI स्थिती",
        "gemini_ready": "⚡ Groq AI (अतिजलद LPU): सक्रिय",
        "gemini_fallback": "ℹ️ Groq AI: ऑफलाईन मोड (API की नाही)",
        "chroma_ready": "📚 क्रोमा डेटाबेस: सज्ज",
        "chroma_missing": "❌ क्रोमा डेटाबेस: उपलब्ध नाही",
        "api_key_expander": "🔑 Groq API Key प्रविष्ट करा",
        "api_key_desc": "अतिजलद एआय योजना उत्तरे व दस्तऐवज तपासणीसाठी आपली Groq API की टाका (console.groq.com):",
        "api_key_label": "Groq API Key (gsk_...):",
        "api_key_help": "ही माहिती फक्त आपल्या संगणकावर .env मध्ये सुरक्षित राहते.",
        "save_env_btn": "💾 .env मध्ये सेव्ह करा",
        "saved_env_msg": ".env मध्ये यशस्वीरीत्या जतन केले!",
        
        # Main Navigation Tabs
        "tab_farmer_assist": "🎯 शेतकरी सहाय्य",
        "tab_drought_explorer": "🌾 दुष्काळ निवारण योजना",
        "tab_ai_assistant": "🤖 एआय सहाय्यक (RAG)",
        "tab_doc_readiness": "📄 कागदपत्रे पडताळणी",
        "tab_db_explorer": "📖 सर्व योजना माहिती",
        
        # Stepper & Navigation Buttons
        "stepper_location": "स्थान",
        "stepper_problem": "समस्या",
        "stepper_details": "तपशील",
        "stepper_assistance": "योजना मदत",
        "btn_continue": "पुढे जा ➡️",
        "btn_back": "⬅️ मागे",
        "btn_start_again": "🔄 पुन्हा सुरू करा",
        "btn_edit_details": "✏️ उत्तरे बदला",
        "btn_change_location": "✏️ स्थान बदला",
        "btn_change_problem": "✏️ समस्या बदला",
        "btn_selected": "निवडलेले आहे",
        "btn_select_this": "ही समस्या निवडा",
        "card_selected_badge": "✅ निवडले",
        "summary_card_location": "📍 निवडलेले स्थान",
        "summary_card_problem": "🌾 निवडलेली समस्या",
        
        # Step 1: Location
        "step1_badge": "पायरी १ / ४: शेतजमीन व स्थान",
        "step1_title": "📍 आपली शेतजमीन कोणत्या जिल्ह्यात व तालुक्यात आहे?",
        "step1_desc": "आपला जिल्हा आणि तालुका निवडा. अधिकृत शासन निर्णय व दुष्काळी महसूल मंडळ तालुका स्तरावर लागू होतात.",
        "step1_err_district": "कृपया पुढे जाण्यापूर्वी आपला जिल्हा निवडा.",
        
        # Step 2: Problem
        "step2_badge": "पायरी २ / ४: मुख्य अडचण",
        "step2_title": "🌾 आपल्या शेतीबाबत सध्या कोणती मुख्य अडचण आहे?",
        "step2_desc": "खालील कार्डमधून आपल्या परिस्थितीशी जुळणारा पर्याय निवडा. आम्ही फक्त संबंधित पुढील प्रश्न विचारू.",
        "step2_err_problem": "कृपया पुढे जाण्यापूर्वी वरीलपैकी एका समस्येचे कार्ड निवडा.",
        "q1_header": "🤝 आपल्या शेतीबाबत सध्या कोणती मुख्य अडचण आहे?",
        "q1_sub": "आपल्या परिस्थितीशी जुळणारा पर्याय खाली निवडा. आम्ही फक्त संबंधित प्रश्न विचारून योग्य शासकीय मदत शोधू.",
        "q1_radio_label": "आपली समस्या निवडा:",
        
        # Step 3: Details Follow-ups
        "step3_badge": "पायरी ३ / ४: परिस्थितीचे तपशील",
        "step3_title": "📋 आपल्या परिस्थितीबाबत थोडी अधिक माहिती द्या",
        "step3_desc": "अचूक शासकीय मदत व पात्रता तपासण्यासाठी खालील साध्या प्रश्नांची उत्तरे द्या.",
        
        "followup_crop_header": "🌾 आपल्या पिकांच्या नुकसानीची माहिती द्या",
        "followup_crops_label": "कोणत्या पिकांचे नुकसान झाले आहे?",
        "followup_crops_help": "या हंगामात पेरलेली एक किंवा अधिक पिके निवडा.",
        "followup_season_label": "चालू कृषी हंगाम:",
        "followup_season_kharif": "खरीप (पावसाळी)",
        "followup_season_rabi": "रब्बी (हिवाळी)",
        "followup_loss_type_label": "पिकांच्या नुकसानीचे स्वरूप काय आहे?",
        "loss_type_select": "-- निवडा --",
        "loss_type_drying": "पावसाअभावी पिके सुकत आहेत",
        "loss_type_reduced": "उत्पादनात मोठी घट (अंशतः नुकसान)",
        "loss_type_failure": "जवळपास संपूर्ण पीक वाया गेले (>७५% नुकसान)",
        "followup_insurance_label": "आपण पीक विमा (PMFBY) उतरवला आहे का?",
        "followup_loss_reported_label": "नुकसानीची पूर्वसूचना ७२ तासांत कृषी विभागास दिली आहे का?",
        "followup_claim_status_label": "आपल्या पीक विमा क्लेमची सद्यस्थिती काय आहे?",
        "claim_not_filed": "अद्याप क्लेम नोंदवला नाही",
        "claim_pending": "नोंदवला आहे — पंचनामा प्रलंबित",
        "claim_rejected": "क्लेम नाकारला गेला",
        "claim_settlement": "भरपाई मिळण्याबाबत तक्रार आहे",
        
        "followup_damage_header": "🌧️ पीक नुकसानीची सविस्तर माहिती",
        "damage_cause_label": "नुकसान कशामुळे झाले?",
        "damage_excess_rain": "अतिवृष्टी / पूर परिस्थिती",
        "damage_hail": "गारपीट (Hailstorm)",
        "damage_pest": "कीड व रोग प्रादुर्भाव",
        "damage_unseasonal": "अवकाळी पाऊस / हवामान बदल",
        "damage_other": "इतर नैसर्गिक आपत्ती",
        "damage_date_label": "नुकसानीची अंदाजे तारीख (उदा. ऑक्टोबर २०२६):",
        
        "followup_insurance_header": "🛡️ पीक विमा तपशील",
        "pmfby_helpline_note": "📞 **पीक विमा हेल्पलाईन:** १८००-२००-७७१० (टोल-फ्री)  \n📱 **क्रॉप इन्शुरन्स ॲप:** नुकसान नोंदवण्यासाठी गुगल प्ले स्टोअरवर उपलब्ध.",
        
        "followup_loan_header": "💰 कृषी कर्ज तपशील",
        "loan_type_label": "आपल्याकडे कोणत्या प्रकारचे कृषी कर्ज आहे?",
        "loan_kcc": "पीक कर्ज (KCC / अल्पमुदत कर्ज)",
        "loan_other": "इतर शेती कर्ज (मध्यम/दीर्घमुदत किंवा अवजारे कर्ज)",
        "loan_repayment_label": "कर्ज परतफेडीची सद्यस्थिती:",
        "loan_status_due": "परतफेडीची मुदत जवळ आली आहे",
        "loan_status_overdue": "थकबाकी झाली आहे",
        "loan_status_notice": "बँकेची वसुली नोटीस आली आहे",
        "loan_help_label": "आपल्याला नेमकी काय मदत हवी आहे?",
        "loan_help_postpone": "कर्ज परतफेडीस मुदतवाढ / १ वर्षाची स्थगिती",
        "loan_help_restructure": "कर्ज पुनर्गठन (अल्पमुदतीचे मध्यम मुदतीत रूपांतर)",
        "loan_help_info": "शासकीय कर्ज सवलतींची अधिकृत माहिती",
        "loan_disclaimer": "⚠️ कर्ज पुनर्गठन, व्याज सवलत व वसुलीस स्थगिती राज्यस्तरीय बँकर्स समिती (SLBC) आणि शासन निर्णयानुसार होते. ही प्रणाली उपलब्ध पर्याय दाखवते — कर्ज थेट माफ करू शकत नाही.",
        
        "followup_elec_header": "⚡ कृषी पंप व वीज बिल तपशील",
        "elec_issue_label": "शेतीपंपाच्या विजेबाबत काय अडचण आहे?",
        "elec_unpaid": "थकीत वीज बिल भरता आले नाही",
        "elec_disconnected": "थकबाकीमुळे वीज पुरवठा खंडित केला आहे",
        "elec_new_conn": "नवीन वीज जोडणी किंवा ट्रान्सफॉर्मरची समस्या",
        "elec_concession": "मुख्यमंत्री बळीराजा वीज सवलत योजनेची माहिती हवी आहे",
        "msedcl_helpline_note": "📞 **महावितरण शेतकरी हेल्पलाईन:** १८००-२१२-३४३५ / १८००-२३३-३४३५ (टोल-फ्री)",
        
        "followup_water_header": "💧 पिण्याच्या पाण्याची टंचाई तपशील",
        "water_info": "दुष्काळात पिण्याच्या पाण्याचा पुरवठा ग्रामपंचायत ठराव व भूजल पातळीनुसार जिल्हाधिकारी कार्यालयामार्फत केला जातो.",
        "water_hint": "आपल्या भागात आपत्कालीन टँकर सुरू होण्यासाठी डाव्या बाजूला योग्य जिल्हा व तालुका निवडल्याची खात्री करा.",
        "water_need_label": "पिण्याच्या पाण्याबाबत नेमकी काय मदत हवी आहे?",
        "water_need_tanker": "गावात आपत्कालीन टँकर सुरू करणे",
        "water_need_repair": "विहीर / विंधनविहीर / नळ पाणीपुरवठा तात्पुरती दुरुस्ती",
        "water_need_both": "टँकर आणि पाणीपुरवठा योजना दुरुस्ती दोन्ही",
        
        "followup_fodder_header": "🐄 चारा व पशुधन मदत तपशील",
        "fodder_need_label": "पशुधनासाठी कोणत्या स्वरूपाची मदत हवी आहे?",
        "fodder_cattle": "जनावरांसाठी चारा / शासकीय चारा छावणी",
        "fodder_health": "पशुवैद्यकीय उपचार व लसीकरण मदत",
        "fodder_both": "चारा आणि पशुआरोग्य या दोन्ही सुविधा",
        
        "followup_work_header": "🏗️ शेती जलसंधारण व रोजगार तपशील",
        "work_type_label": "आपल्याला कोणत्या स्वरूपाची मदत हवी आहे?",
        "work_conservation": "शेतातील जलसंधारण कामे (शेततळे, सलग समपातळी चर)",
        "work_mgnrega": "रोजगार हमी कामाची गरज (मनरेगा १५० दिवस मजुरी)",
        "work_both": "शेती कामे आणि मजुरी रोजगार दोन्ही",
        
        "followup_rev_header": "📚 शेतसारा व शैक्षणिक शुल्क सवलत",
        "rev_type_label": "कोणत्या प्रकारची सवलत हवी आहे?",
        "rev_tax": "जमीन महसूल / शेतसारा माफी",
        "rev_fees": "शाळा किंवा महाविद्यालयीन परीक्षा शुल्क माफी",
        "rev_both": "शेतसारा आणि शैक्षणिक फी माफी दोन्ही",
        "rev_beneficiary_label": "लाभार्थी कोण आहेत?",
        "rev_self": "स्वतः शेतकरी",
        "rev_student": "कुटुंबातील शिक्षण घेणारे विद्यार्थी",
        
        "followup_not_sure_header": "ℹ️ सर्वसमावेशक दुष्काळ निवारण योजना माहिती",
        
        # Step 4: Assistance Results
        "step4_badge": "पायरी ४ / ४: शासकीय योजना व मदत",
        "step4_title": "🎯 आपल्यासाठी संभाव्य शासकीय योजना व मदत",
        "step4_desc": "अधिकृत शासन निर्णय व नियमांनुसार पारदर्शकपणे निवडलेली मदत खालीलप्रमाणे आहे.",
        
        # Progress & Action Button
        "progress_label": "माहिती संकलन प्रगती:",
        "btn_find_assistance": "🔍 संबंधित शासकीय योजना शोधा",
        "btn_searching": "अधिकृत शासन निर्णय व योजना शोधत आहोत...",
        "initial_guidance": "👆 वरील पर्यायांमधून आपली समस्या निवडा, काही सोप्या प्रश्नांची उत्तरे द्या आणि **'संबंधित शासकीय योजना शोधा'** बटनावर क्लिक करा.",
        
        # Results Section
        "results_summary_title": "📋 आपल्या समस्येचा सारांश",
        "results_no_match_title": "⚠️ सध्या निवडलेल्या निकषांनुसार थेट लागू होणारी योजना आढळली नाही.",
        "results_improve_title": "🔄 अधिक अचूक परिणामांसाठी पुढील गोष्टी करा:",
        "results_next_steps_title": "🧭 शेतकऱ्यांसाठी पुढील आवश्यक पावले",
        "results_best_match_tag": "✅ आपल्यासाठी सर्वात उपयुक्त ठरणारी योजना",
        "results_other_matches_title": "🔍 इतर संबंधित पर्यायी शासकीय योजना",
        "results_why_matched": "💡 ही योजना आपल्यासाठी का निवडली गेली?",
        "results_eligibility_status": "📊 आपली पात्रता तपासणी स्थिती",
        "results_important_conditions": "📋 योजनेच्या अधिकृत अटी व नियम",
        "results_action_steps": "✅ आपण आता काय केले पाहिजे?",
        "results_documents_ready": "📁 आवश्यक कागदपत्रे (या योजनेसाठी)",
        "results_official_link": "🔗 अधिकृत सरकारी पोर्टल / अर्ज लिंक",
        "results_source_info": "📰 अधिकृत शासन निर्णय व संदर्भ माहिती",
        
        # Tab 2 Explorer
        "t2_header": "🌾 महाराष्ट्र शासन दुष्काळ निवारण योजना माहिती",
        "t2_sub": "६ अधिकृत दुष्काळ निवारण प्रवर्गांनुसार अधिकृत शासन निर्णय (GR), परिपत्रके आणि मदत योजनांची माहिती मिळवा.",
        "t2_search_label": "🔍 योजनेचे नाव किंवा शब्दाने शोधा (उदा. 'कर्ज', 'वीज', 'चारा', 'मनरेगा'):",
        "t2_cat_filter": "प्रवर्गानुसार निवडा",
        "t2_all_cats": "सर्व प्रवर्ग",
        "t2_status_filter": "स्थिती फिल्टर",
        "t2_active_only": "केवळ सक्रिय व पडताळणी केलेले",
        "t2_all_status": "सर्व (जुने व नमुने समाविष्ट)",
        
        # Tab 3 RAG Assistant
        "t3_header": "🤖 योजना सेतू AI - शेतकरी प्रश्नोत्तरे",
        "t3_sub": "महाराष्ट्रातील दुष्काळ योजना, पात्रता अटी, मदतीची मुदत किंवा कागदपत्रांविषयी थेट प्रश्न विचारा. उत्तरे अधिकृत शासन निर्णयांवर आधारित दिली जातील.",
        "t3_suggested_label": "शेतकऱ्यांचे नेहमीचे प्रश्न:",
        "t3_q1": "💳 मला पीक कर्ज पुनर्गठन किंवा कर्जमाफी हवी आहे",
        "t3_q2": "⏱️ पीक नुकसानीची ७२ तासांची पूर्वसूचना मुदत काय आहे?",
        "t3_q3": "⚡ दुष्काळात शेतीपंपाच्या वीज बिलात काय सवलत आहे?",
        "t3_input_label": "आपला प्रश्न येथे लिहा (मराठी किंवा इंग्रजीत):",
        "t3_input_placeholder": "उदा. दुष्काळात पीक नुकसान भरपाईसाठी पंचनामा कसा करावा?",
        "t3_btn_ask": "एआय सहाय्यकास विचारा",
        "t3_spinner": "अधिकृत शासन निर्णयांतून माहिती शोधून उत्तर तयार करत आहोत...",
        "t3_answer_title": "💡 उत्तर:",
        "t3_sources_title": "🔗 अधिकृत संदर्भ व शासन निर्णय:",
        
        # Tab 4 Document Readiness
        "t4_header": "📋 शेतकरी कागदपत्रे पूर्वतयारी सूची",
        "t4_sub": "तलाठी, तहसील किंवा बँकेत जाण्यापूर्वी आपली कोणती कागदपत्रे तयार आहेत ते तपासा.\n\n🔒 **गोपनीयता हमी:** कागदपत्रांचे फोटो किंवा खासगी माहिती अपलोड करण्याची गरज नाही. मूळ कागदपत्रे स्वतःकडे सुरक्षित ठेवा.",
        "t4_select_scheme": "कागदपत्रे तपासण्यासाठी योजना निवडा:",
        "t4_readiness_status": "कागदपत्रे तयारी स्थिती:",
        "t4_complete_badge": "🎉 १००% कागदपत्रे तयार आहेत! आपण या योजनेच्या अर्जासाठी आवश्यक कार्यालयात जाऊ शकता.",
        "t4_ready_checkbox_prefix": "माझ्याकडे हे कागदपत्र तयार आहे",
        
        # Tab 5 Database Explorer
        "t5_header": "📖 सर्व नोंदणीकृत योजनांची माहिती",
        "t5_sub": "डेटाबेसमधील सर्व अधिकृत योजना, त्यांचे नियम, अटी व शासन निर्णय तपासा.",
        "t5_search_label": "🔍 योजना शोधा:",
        "t5_cat_filter": "दुष्काळ निवारण प्रवर्ग निवडा",
        
        # Resources & Helplines
        "resources_header": "📚 अधिकृत सरकारी पोर्टल्स व शेतकरी हेल्पलाईन",
        "portals_title": "🏛️ अधिकृत शासकीय संकेतस्थळे",
        "helplines_title": "📞 अधिकृत शेतकरी हेल्पलाईन क्रमांक",
        "kisan_call_center": "किसान कॉल सेंटर (संपूर्ण भारत): १८००-१८०-१५५१ (टोल-फ्री, सकाळी ६ ते रात्री १०)",
        "pmfby_helpline": "पीक विमा (PMFBY) टोल-फ्री हेल्पलाईन: १८००-२००-७७१०",
        "msedcl_helpline": "महावितरण कृषी पंप हेल्पलाईन: १८००-२१२-३४३५ / १८००-२३३-३४३५",
        "pmkisan_helpline": "पीएम-किसान हेल्पलाईन: १५५२६१ / ०११-२४३००६०६",
        "cm_grievance": "महाराष्ट्र मुख्यमंत्री तक्रार निवारण कक्ष: १८००-१२०-८०४०",
        
        # Recommendation & Match Card Labels
        "rec_status_verified": "संभाव्य उपयुक्त शासकीय मदत — अंतिम अधिकृत खात्री आवश्यक",
        "rec_status_expired": "हा जुना / पूर्वीचा शासन निर्णय आहे. तो सध्या चालू आहे का याची खात्री करा.",
        "rec_status_unverified": "नमुना माहिती — अंतिम पडताळणीसाठी स्थानिक तहसील कार्यालयात खात्री करा.",
        "rec_badge_expired": "⌛ जुना / मुदत संपलेला शासन निर्णय",
        "rec_badge_unverified": "⚠️ नमुना माहिती — अधिकृत खात्री आवश्यक",
        "rec_help_with": "या योजनेतून काय मदत मिळू शकते:",
        "rec_your_problem": "आपली निवडलेली समस्या:",
        "rec_general_match": "संपूर्ण राज्यस्तरीय निकषांवर आधारित सर्वसाधारण जुळणी.",
        "rec_elig_disclaimer": "हे वर्गीकरण आपल्या उत्तरांवर आधारित आहे. हा कोणताही अंतिम सरकारी निर्णय नाही.",
        "rec_confirmed_answers": "उत्तरांनुसार जुळणाऱ्या बाबी",
        "rec_need_confirm": "खात्री करणे आवश्यक",
        "rec_possible_issues": "संभाव्य त्रुटी / अडचणी",
        "rec_confirmed_expander": "✅ उत्तरांनुसार जुळणाऱ्या बाबी ({count})",
        "rec_need_confirm_expander": "❓ खात्री करणे आवश्यक ({count})",
        "rec_possible_issues_expander": "⚠️ संभाव्य त्रुटी / अडचणी ({count})",
        "rec_need_confirm_caption": "यासाठी अधिकृत तपासणी किंवा सरकारी मंजुरी आवश्यक आहे — परस्पर पात्र समजू नका.",
        "rec_possible_issues_caption": "आपल्या उत्तरांनुसार या अटींची पूर्तता होत नसण्याची शक्यता आहे.",
        "rec_conditions_caption": "खालील सर्व अटी केवळ '{scheme_name}' या योजनेच्या आहेत. इतर कोणत्याही योजनेच्या अटी येथे दाखवल्या नाहीत.",
        "rec_no_conditions": "कोणत्याही विशिष्ट अटी नमूद केलेल्या नाहीत. अधिकृत मार्गदर्शक तत्त्वे तपासा.",
        "rec_mandatory_tag": "🔴 अनिवार्य",
        "rec_conditional_tag": "🔵 परिस्थितीनुसार",
        "rec_doc_mandatory": "📌 अनिवार्य",
        "rec_doc_conditional": "ℹ️ परिस्थितीनुसार",
        "rec_doc_caption": "खाली दिलेली कागदपत्रे केवळ '{scheme_name}' या योजनेसाठी आहेत. 'परिस्थितीनुसार' दर्शवलेली कागदपत्रे आपल्या स्थितीवर अवलंबून आहेत.",
        "rec_no_docs": "कोणत्याही विशिष्ट कागदपत्रांची यादी उपलब्ध नाही. अधिकृत मार्गदर्शक सूचना पहा.",
        "rec_no_url": "विशिष्ट अधिकृत संकेतस्थळ उपलब्ध नाही. शासन निर्णयांसाठी maharashtra.gov.in ला भेट द्या.",
        "rec_status_label": "स्थिती",
        "rec_source_label": "अधिकृत स्रोत",
        "rec_last_verified_label": "पडताळणी दिनांक",
        "rec_source_type_label": "स्रोत प्रकार",
        "rec_verified_source_tag": "✅ पडताळणी केलेला अधिकृत स्रोत",
        "rec_unverified_source_tag": "⚠️ अप्रमाणित / नमुना",
        "rec_govt_suffix": "शासन",

        # Action Steps (PMFBY, SDRF, Loan, Electricity, Fodder, MGNREGA, Default)
        "step_pmfby_1": "आपल्या बँकेच्या पासबुकात किंवा केसीसी कर्ज खात्यात पीक विम्याचा हप्ता कापला गेला आहे का ते तपासा.",
        "step_pmfby_2": "विमा असल्यास ७२ तासांच्या आत क्रॉप इन्शुरन्स ॲप किंवा सीएससी केंद्रावर नुकसानीची पूर्वसूचना नोंदवा.",
        "step_pmfby_3": "पीक नुकसानीचा संयुक्त पंचनामा करण्यासाठी आपल्या तलाठी किंवा कृषी सहाय्यकांशी संपर्क साधा.",
        "step_pmfby_4": "आपल्या विम्याच्या दाव्याची स्थिती pmfby.gov.in वर तपासा किंवा १८००-२००-७७१० वर कॉल करा.",

        "step_sdrf_1": "आपला तालुका दुष्काळग्रस्त म्हणून अधिकृतपणे जाहीर झाला आहे का याची maharashtra.gov.in वर खात्री करा.",
        "step_sdrf_2": "तलाठ्याकडे ७/१२ उतारा, ८-अ आणि आधार कार्डसह अर्ज सादर करा.",
        "step_sdrf_3": "तलाठी व कृषी सहाय्यकांच्या संयुक्त पंचनाम्यात ३३% पेक्षा जास्त नुकसान झाल्याचे नमूद असल्याची खात्री करा.",
        "step_sdrf_4": "मंजुरी व मदतीसाठी मंडळ अधिकारी किंवा तहसीलदार कार्यालयात पाठपुरावा करा.",

        "step_loan_1": "आपल्या बँक शाखेत (राष्ट्रीयीकृत बँक, ग्रामीण बँक किंवा जिल्हा मध्यवर्ती बँक) कर्ज कागदपत्रांसह भेट द्या.",
        "step_loan_2": "पीक कर्ज पुनर्गठन किंवा कर्ज वसुली स्थगितीसाठी लेखी अर्ज सादर करा.",
        "step_loan_3": "शाखा व्यवस्थापकाकडे दुष्काळी सवलतींबाबतच्या लागू शासन निर्णयाची (GR) माहिती घ्या.",
        "step_loan_4": "उशीर करू नका — वेळेत अर्ज केल्यास वसुली कारवाईपासून संरक्षण मिळण्यास मदत होते.",

        "step_elec_1": "आपला महावितरणचा १२ अंकी कृषी ग्राहक क्रमांक तयार ठेवा.",
        "step_elec_2": "बिल दुरुस्ती व सवलतीसाठी जवळच्या महावितरण उपविभाग कार्यालयाशी संपर्क साधा.",
        "step_elec_3": "वीज पुरवठा खंडित किंवा बिलाबाबतच्या तक्रारींसाठी १८००-२१२-३४३५ वर संपर्क साधा.",
        "step_elec_4": "कृषी पंपांच्या वीज बिल सवलतीच्या लागू शासन निर्णयाची माहिती घ्या.",

        "step_fodder_1": "आपल्या गरजेची नोंद करण्यासाठी ग्रामपंचायत किंवा ग्रामसेवकांशी संपर्क साधा.",
        "step_fodder_2": "पाणी किंवा चाऱ्याच्या टंचाईबाबत तालुका कृषी अधिकारी किंवा जिल्हाधिकारी कार्यालयात कळवा.",
        "step_fodder_3": "आपल्या गावात पिण्याच्या पाण्यासाठी टँकर मंजुरी झाली आहे का ते तपासा.",
        "step_fodder_4": "शासकीय चारा छावण्यांसाठी पशुसंवर्धन विभागाशी संपर्क साधा (ahd.maharashtra.gov.in).",

        "step_mgnrega_1": "आपल्या कुटुंबाकडे ग्रामपंचायतीचे सक्रिय मनरेगा job card असल्याची खात्री करा.",
        "step_mgnrega_2": "ग्रामपंचायतीकडे कामाची लेखी मागणी करा — १५ दिवसांत काम मिळणे हा आपला हक्क आहे.",
        "step_mgnrega_3": "आपल्या गावातील मंजूर कामे आणि मजुरीसाठी nrega.nic.in संकेतस्थळ पहा.",

        "step_default_1": "आपल्या स्थानिक तलाठी, ग्रामसेवक किंवा तालुका कृषी अधिकाऱ्यांशी संपर्क साधा.",
        "step_default_2": "खालील विभागात नमूद केलेली आवश्यक कागदपत्रे जमा करा.",
        "step_default_3": "खाली दिलेल्या अधिकृत संकेतस्थळावरून किंवा कार्यालयातून अर्ज करा.",
        "step_default_4": "कोणत्याही मध्यस्थांवर किंवा दलालांवर विश्वास ठेवू नका — थेट शासकीय यंत्रणेमार्फत अर्ज करा.",

        # Summary Banner & Result Details
        "summary_problem": "समस्या",
        "summary_district": "जिल्हा",
        "summary_taluka": "तालुका",
        "summary_crops": "पिके",
        "summary_insurance": "पीक विमा",
        "summary_additional_details": "अतिरिक्त माहिती:",
        "alt_other_measures_caption": "इतर {count} संभाव्य पर्याय उपलब्ध आहेत. वरील मुख्य योजना आपल्या समस्येसाठी सर्वाधिक योग्य आहे.",
        "no_match_district_hint": "👉 **कृपया डाव्या बाजूला आपला जिल्हा निवडा.** अनेक योजना विशिष्ट भागासाठी असतात.",
        "no_match_samples_hint": "👉 सर्व संभाव्य पर्याय पाहण्यासाठी प्रगत पर्यायांमध्ये 'नमुना योजना समाविष्ट करा' सक्षम करा.",
        "no_match_bank_hint": "👉 थेट आपल्या **कर्ज देणाऱ्या बँक शाखेत** जा — कर्ज पुनर्गठन बँकेमार्फत थेट केले जाते.",
        "no_match_officer_hint": "👉 स्थानिक महसूल मंडळ दुष्काळ घोषणेसाठी आपल्या तलाठी किंवा कृषी अधिकाऱ्यांशी संपर्क साधा.",

        # Card common labels
        "displaying_relief_measures": "एकूण **{count}** दुष्काळ निवारण योजना दाखवत आहोत:",
        "displaying_kb_records": "एकूण **{count}** नोंदणीकृत योजना दाखवत आहोत:",
        "tag_verified_gr": "✅ पडताळणी केलेला अधिकृत शासन निर्णय / पोर्टल",
        "tag_prototype_sample": "⚠️ अप्रमाणित नमुना माहिती",
        "tag_verified_short": "✅ प्रमाणित",
        "tag_sample_short": "⚠️ नमुना",
        "unverified_warning_card": "⚠️ ही केवळ नमुना माहिती आहे. अधिकृत तपशिलांसाठी स्थानिक तहसील कार्यालयात संपर्क साधा.",
        "card_purpose_objective": "🎯 योजनेचा उद्देश व स्वरूप:",
        "card_objective": "🎯 उद्देश:",
        "card_purpose": "🎯 उद्देश:",
        "card_eligible_talukas": "📍 पात्र तालुके:",
        "card_effective_period": "⏱️ कालावधी:",
        "card_assistance_type": "मदत प्रकार:",
        "card_insurance_prereq": "पीक विमा पूर्वअट:",
        "card_eligible_districts": "पात्र जिल्हे:",
        "card_eligible_crops": "पात्र पिके:",
        "card_source_type": "स्रोत प्रकार:",
        "card_last_verified": "शेवटची पडताळणी:",
        "card_citation": "संदर्भ:",
        "card_yes": "होय",
        "card_no": "नाही",
        "card_all": "सर्व",
        "card_active": "सक्रिय",
        "card_not_specified": "नमूद नाही",
        "card_unknown": "अज्ञात",
        "card_general": "सर्वसाधारण",
        "card_historical_tag": " (⌛ जुने / मुदत संपलेले)",
        "card_verified_official_data": "पडताळणी केलेली अधिकृत माहिती",

        # Tab 4 Document Readiness
        "t4_doc_optional_tag": "🔵 ऐच्छिक",
        "t4_doc_purpose": "उद्देश:",
        "t4_no_docs": "{scheme_name} साठी कोणतीही विशिष्ट कागदपत्रे नमूद नाहीत.",

        # Helplines Local
        "helpline_local_office": "स्थानिक मदत: आपल्या ग्रामपंचायत, तलाठी सज्जा किंवा तालुका कृषी कार्यालयाशी (TAO) संपर्क साधा.",
        "ai_input_warning": "कृपया प्रश्न प्रविष्ट करा / Please enter a question.",
        
        # Footer
        "footer_text": "योजना सेतू AI — महाराष्ट्र शेतकरी साहाय्य प्रणाली | कृत्रिम बुद्धिमत्ता व डेटा सायन्स अभियांत्रिकी प्रकल्प. अधिकृत शासन निर्णयांवर आधारित व पूर्णपणे बिगर-व्यावसायिक.",
    }
}


def get_current_language() -> str:
    """Returns the current language code ('en' or 'mr') from session state."""
    return st.session_state.get("selected_lang_code", "en")


def set_language(lang_code: str) -> None:
    """Updates the selected language code in session state."""
    if lang_code in ["en", "mr"]:
        st.session_state["selected_lang_code"] = lang_code


def t(key: str, default: Optional[str] = None, lang: Optional[str] = None, **kwargs) -> str:
    """
    Retrieve localized string for `key`.
    Falls back to English if key missing in selected language, or `default`, or `key`.
    Supports .format(**kwargs) substitution if parameters are passed.
    """
    target_lang = lang or get_current_language()
    
    # Check target language
    lang_dict = TRANSLATIONS.get(target_lang, {})
    text = lang_dict.get(key)
    
    # Fallback to English
    if text is None:
        text = TRANSLATIONS.get("en", {}).get(key)
        
    # Fallback to default or key
    if text is None:
        text = default if default is not None else key
        
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
            
    return text


def get_localized_problem_option(idx: int, lang: Optional[str] = None) -> str:
    """Returns the localized problem text for problem index 0-9."""
    target_lang = lang or get_current_language()
    if target_lang == "mr" and 0 <= idx < len(MARATHI_PROBLEM_OPTIONS):
        return MARATHI_PROBLEM_OPTIONS[idx]
    
    from utils.form_helpers import FARMER_PROBLEM_OPTIONS
    if 0 <= idx < len(FARMER_PROBLEM_OPTIONS):
        return FARMER_PROBLEM_OPTIONS[idx]
        
    return f"Problem {idx + 1}"


def get_problem_cards(lang: Optional[str] = None) -> List[Dict]:
    """Returns the 10 problem cards localized for display in Step 2."""
    target_lang = lang or get_current_language()
    cards = []
    for card in PROBLEM_CARD_DATA:
        cards.append({
            "id": card["id"],
            "icon": card["icon"],
            "title": card["title_mr"] if target_lang == "mr" else card["title_en"],
            "desc": card["desc_mr"] if target_lang == "mr" else card["desc_en"],
        })
    return cards


def get_localized_category(category_name: str, lang: Optional[str] = None) -> str:
    """Returns the localized title of a drought relief category."""
    target_lang = lang or get_current_language()
    if target_lang == "mr" and category_name in MARATHI_CATEGORIES:
        return MARATHI_CATEGORIES[category_name]
    return category_name


def get_document_guidance(doc_name: str, lang: Optional[str] = None) -> Optional[str]:
    """Returns localized guidance text for a standard document name."""
    target_lang = lang or get_current_language()
    
    guidance_map_en = {
        "7/12": "🏛️ Local Talathi office or download digitally via https://bhulekh.mahabhumi.gov.in",
        "8-A": "🏛️ Local Talathi office or Mahabhulekh portal",
        "Aadhaar": "💳 Mobile number must be linked for biometric / OTP e-KYC",
        "Bank": "🏦 Active savings account seeded with NPCI / Aadhaar DBT",
        "Panchnama": "🌾 Joint survey conducted by Talathi, Gram Sevak, and Agriculture Assistant",
        "Pik Pahani": "📱 Recorded via Maharashtra e-Pik Pahani mobile application",
        "Kisan Credit Card": "🏦 Loan sanction letter / account statement from lending bank",
        "Electricity": "⚡ MSEDCL consumer number / recent agricultural electricity bill",
        "Caste": "📜 Sub-Divisional Officer (SDO) / Aaple Sarkar portal",
    }
    
    guidance_map_mr = {
        "7/12": "🏛️ स्थानिक तलाठी कार्यालय किंवा https://bhulekh.mahabhumi.gov.in वरून डिजिटल डाउनलोड",
        "8-A": "🏛️ स्थानिक तलाठी कार्यालय किंवा महाभूलेख पोर्टल",
        "Aadhaar": "💳 बायोमेट्रिक / OTP ई-केवायसीसाठी मोबाईल क्रमांक जोडलेला असणे आवश्यक",
        "Bank": "🏦 एनपीसीआय / आधार डीबीटी (DBT) जोडलेले सक्रिय बचत बँक खाते",
        "Panchnama": "🌾 तलाठी, ग्रामसेवक व कृषी सहाय्यक यांच्यामार्फत केलेला संयुक्त पंचनामा",
        "Pik Pahani": "📱 महाराष्ट्र शासनाच्या ई-पीक पाहणी मोबाईल ॲपद्वारे नोंदवलेले पीक",
        "Kisan Credit Card": "🏦 कर्ज वाटप पत्र / कर्ज खात्याचा बँक उतारा",
        "Electricity": "⚡ महावितरण कृषी वीज ग्राहक क्रमांक / अलीकडील वीज बिल",
        "Caste": "📜 उपविभागीय अधिकारी (SDO) / आपले सरकार पोर्टलवरून प्राप्त जात प्रमाणपत्र",
    }
    
    g_map = guidance_map_mr if target_lang == "mr" else guidance_map_en
    for key, val in g_map.items():
        if key.lower() in doc_name.lower():
            return val
    return None


# =====================================================================
# GEOGRAPHIC, SCHEME, CONDITION & DOCUMENT LOCALIZATION
# =====================================================================
from utils.geo_and_scheme_i18n import (
    MARATHI_DISTRICTS,
    MARATHI_TALUKAS,
    MARATHI_SCHEME_NAMES,
    MARATHI_SCHEME_PURPOSES,
    MARATHI_CONDITION_CATEGORIES,
    MARATHI_CONDITION_TEXTS,
    MARATHI_DOCUMENTS,
    MARATHI_DOCUMENT_DESCRIPTIONS,
    get_localized_district,
    get_localized_taluka,
    get_localized_scheme_name,
    get_localized_scheme_purpose,
    get_localized_condition_category,
    get_localized_condition_text,
    get_localized_document_name,
    get_localized_document_desc,
)

