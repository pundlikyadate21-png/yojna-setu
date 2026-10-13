# 🌾 Yojna Setu AI: Project Final Report & System Documentation

**Project Title:** Yojna Setu AI — An Agentic AI System for Farmer Relief and Government Scheme Assistance in Maharashtra  
**Domain:** Artificial Intelligence, Retrieval-Augmented Generation (RAG), Natural Language Processing, and Agricultural Technology (AgTech)  
**Academic / Engineering Level:** Final Year Project / Production-Grade AgTech Solution  
**Status:** All 6 Core Phases Completed | 93/93 Automated Unit & E2E Tests Verified (92 Passed, 1 Skipped)  

---

## 1. 📌 Executive Summary

Maharashtra faces recurring severe droughts, particularly across the Marathwada and Vidarbha rain-shadow regions (e.g., Beed, Jalna, Dharashiv, Chhatrapati Sambhajinagar, Solapur). While the Central and State Governments announce numerous relief packages, subsidies, loan restructuring orders, tanker services, and insurance mechanisms, **millions of vulnerable smallholder farmers fail to access benefits due to:**

1. **Information Asymmetry & Policy Fragmentation:** Schemes are scattered across multiple departments (Revenue, Agriculture, Animal Husbandry, Water Resources, Energy) published in disparate Government Resolutions (GRs).
2. **Harmful Rumors & Black-Box Misinformation:** Unverified claims about "blanket loan waivers" (*Karj Mafi*) lead farmers to default unintentionally on restructuring deadlines.
3. **Digital & Language Divide:** Complex English and bureaucratic Marathi portals confuse rural farmers with low digital literacy.
4. **Document Ineligibility:** Farmers arrive at Tehsil or Talathi offices with incomplete documentation, wasting critical time and money during agricultural crises.

**Yojna Setu AI** is an intelligent, explainable, and grounded AI relief assistance system designed to bridge this last-mile gap. It combines **deterministic rule-based matching**, **state-of-the-art grounded Retrieval-Augmented Generation (RAG) via Google Gemini 3.8/2.5 Flash**, **multimodal in-memory computer vision for document readiness**, and **full Marathi-English bilingual localization** to provide transparent, trustworthy assistance to drought-affected farmers.

---

## 2. 🤖 Complete Breakdown of APIs, LLMs, and Models Used

The system leverages a synergistic stack of generative AI, vector search, relational storage, and computer vision:

| Component / Layer | Technology / Model / Library | Version / Endpoint | Exact Role in Yojna Setu AI |
|---|---|---|---|
| **Primary Large Language Model (LLM)** | **Google Gemini 3.8 Flash** (`gemini-3.8-flash`) | Google GenAI API v1 / 2026 Model Family | Powers grounded conversational reasoning in the RAG pipeline. Synthesizes contextual answers with strict anti-hallucination guardrails in English and fluent Marathi. |
| **Multimodal Vision Model** | **Google Gemini 3.8 Flash Vision** (`gemini-3.8-flash`) | Multimodal Content Generation (`models.generate_content`) | Inspects uploaded crop damage panchnamas, 7/12 extracts, and Aadhaar cards in-memory to check visual layout conformity without storing private images. |
| **Official AI SDK** | `google-genai` | `google-genai>=0.1.0` | Google's unified Python SDK for authenticating and querying Gemini models (`from google import genai`, `client.models.generate_content`). |
| **Vector Database & Search API** | **ChromaDB** (`chromadb`) | `chromadb>=0.4.22` (Local Persistent Client) | Performs cosine and L2 similarity semantic vector retrieval on verified scheme text chunks (`data/chroma_db`). Operates 100% locally with zero external API fees for vector storage. |
| **Relational Database Engine (Local)** | **SQLite 3** (`sqlite3`) | Standard Library (C-Engine) | Stores verified scheme records, conditions, eligibility parameters, and document requirements with ACID guarantees and foreign-key constraints. |
| **Relational Database Engine (Cloud)** | **PostgreSQL** (`psycopg2-binary`) | `psycopg2-binary>=2.9.9` | Enterprise cloud database adapter with automated migration script (`data/migrate_sqlite_to_postgres.py`) for production deployments on Render, Supabase, or AWS RDS. |
| **User Interface Framework** | **Streamlit** | `streamlit>=1.30.0` | Reactive web application platform featuring a 4-tab dashboard, responsive cards, interactive steppers, file uploaders, and bilingual language switches. |
| **Image Processing Engine** | **Pillow (PIL)** | `Pillow>=10.0.0` | Validates file size (≤ 5MB), checks image formats (JPG, PNG, WEBP), and prepares in-memory byte buffers for vision AI without touching disk storage. |
| **Data Manipulation & Analysis** | **Pandas** | `pandas>=2.0.0` | In-memory scheme filtering, tabulations, data transformations, and fallback CSV management. |
| **Automated Testing Framework** | **Pytest** | `pytest>=7.4.0` | Runs 93 comprehensive unit tests, mock API evaluations, RAG regression tests, and end-to-end integration workflows. |
| **Environment Configuration** | `python-dotenv` | `python-dotenv>=1.0.1` | Safely isolates API credentials (`GEMINI_API_KEY`) and database connection strings (`DATABASE_URL`) from source control. |

---

## 3. 🏛️ High-Level System Architecture

Yojna Setu AI is architected with a **defense-in-depth, hybrid-AI paradigm**: deterministic rules protect against life-critical errors (deadlines, financial eligibility), while generative AI enhances natural communication and semantic knowledge search.

```mermaid
flowchart TD
    subgraph ClientLayer["🖥️ Frontend & Farmer Interface (Streamlit)"]
        UI["Bilingual UI (English & मराठी)"]
        F1["Distress Intake Form\n(District, Crops, Loss, Insurance)"]
        F2["Scheme Explorer\n(6 Relief Categories)"]
        F3["RAG AI Assistant Chatbot\n(Grounded Q&A)"]
        F4["Document Readiness & Vision Inspector"]
    end

    subgraph ValidationEngine["🛡️ Input Validation & Guardrails"]
        VAL["Validators Module (utils/validators.py)\nDistrict, Crop, Date & URL Integrity"]
    end

    subgraph DecisionLayer["⚖️ Transparent Rule-Based Matcher Engine"]
        MAT["4-Tier Matcher (utils/matcher.py)\n1. Location & Taluka Eligibility\n2. Crop Category Compatibility\n3. Distress Need Alignment\n4. Insurance Preconditions"]
        EXP["Explainability Engine:\n• 'Why this Matched' reasons\n• Missing Info Checklist\n• Non-guarantee Disclaimers"]
    end

    subgraph DataLayer["💾 Dual-Engine Knowledge Base"]
        direction TB
        SQLITE[("Local SQLite Database\ndata/drought_sahayak.db")]
        PG[("Production PostgreSQL\n(Render / Supabase / AWS)")]
        MIG["Migration Tool\ndata/migrate_sqlite_to_postgres.py"]
        SEED["Verified Master JSON\ndata/seed_schemes.json"]
        SQLITE <--> MIG <--> PG
        SEED --> SQLITE
    end

    subgraph RAGLayer["🧠 Retrieval-Augmented Generation (RAG) & Vision"]
        CHROMA[("ChromaDB Vector Store\ndata/chroma_db")]
        INDEX["Vector Indexer (utils/indexer.py)"]
        RET["Top-K Semantic Retriever"]
        GEMINI["Google Gemini 3.8 Flash LLM\n(Strict Grounded Prompt)"]
        VISION["Gemini 3.8 Flash Vision\n(In-Memory Document Inspector)"]
        SQLITE --> INDEX --> CHROMA --> RET --> GEMINI
    end

    UI --> F1 & F2 & F3 & F4
    F1 --> VAL --> MAT
    MAT --> EXP --> UI
    DATA_ACCESS["Data Loader (utils/data_loader.py)"]
    DATA_ACCESS --> SQLITE & PG
    MAT -.-> DATA_ACCESS
    F3 --> RET
    RET --> GEMINI --> UI
    F4 --> VISION --> UI
```

---

## 4. 🌟 Key Innovations & Distinctive Technical Features

### 1. Hybrid Deterministic + Generative Architecture (Anti-Hallucination)
- **Problem in Traditional LLMs:** In critical domains like government relief, generic LLMs frequently hallucinate deadlines, fabricate scheme names, or falsely promise funds.
- **Yojna Setu AI Solution:** The core matching is **100% deterministic and rule-based** (`utils/matcher.py`). The LLM is only utilized for grounded synthesis (`utils/rag_engine.py`) using strictly retrieved context from government-verified records. If the database does not contain the answer, the LLM is explicitly instructed to decline rather than fabricate.

### 2. Loan Waiver Rumor Control Engine (*Karj Mafi Guardrail*)
- Rural areas suffer from severe political rumors regarding unconditional loan waivers.
- Yojna Setu AI incorporates a specialized, policy-accurate resolution:
  - Detects queries regarding *Karj Mafi* or debt relief.
  - Explains clearly that unconditional blanket loan waivers are **not** active drought relief schemes.
  - Automatically retrieves the verified relief: **Maharashtra State Drought Crop Loan Restructuring & Recovery Moratorium** (converts short-term crop loans into 3–5 year medium loans with a 1-year moratorium and stay on coercive recovery in notified drought talukas).

### 3. Explainable AI with "Why this Matched" and Missing Information Checklist
- Instead of showing an opaque list of schemes, every match provides:
  - Exact reasons why it matched the farmer's specific profile (e.g., *"Matched because your location Beed is in the drought-notified Marathwada region"*).
  - **Missing Information Checklist:** Alerts the farmer to missing prerequisites before they visit the office (e.g., *"Intimation of loss must be reported within 72 hours of damage via the Crop Insurance App"*).
  - **Mandatory Non-Guarantee Disclaimer:** Reminds farmers that AI matching assists discovery, but final disbursal rests with government authorities (Tehsildar/Talathi/Bank).

### 4. Zero-Retention, Privacy-First Multimodal Document Inspector
- Farmers can upload images of their land extract (7/12), crop sowing certificate (*Pik Pahani*), or bank passbook.
- **Privacy Architecture:**
  - Files are processed strictly in RAM buffers (BytesIO). No files are saved to server disk or persistent storage.
  - The model inspects visual layout and header typography to verify superficial document type match.
  - Explicit system prompt instructions forbid extracting, logging, or storing Aadhaar numbers, phone numbers, or private identities.

### 5. Native Marathi-English Localization (मराठी आणि इंग्रजी द्विभाषिक)
- Built for rural inclusivity:
  - All 10 distress problem cards (Crop Loss, Water Scarcity, Livestock Fodder, Loan Difficulties, Electricity Bill Relief, etc.) are fully translated with culturally nuanced agricultural terms.
  - Step-by-step navigation, eligibility badges, checklists, and RAG responses generate native Devanagari text while preserving official scheme acronyms (PMFBY, SDRF, PoCRA) and Government Resolution (GR) numbers.

### 6. Production-Ready Dual-Database Engine with Zero-Downtime Migration
- Seamless transition between development and high-availability production:
  - Automatically runs on local SQLite without needing complex database setup.
  - Connects to enterprise PostgreSQL simply by setting `DB_TYPE=postgres` or `DATABASE_URL`.
  - Includes a idempotent migration utility (`data/migrate_sqlite_to_postgres.py`) with foreign-key preservation.

---

## 5. 📂 Comprehensive Codebase Structure

```
Drought Sahayak/
├── app.py                            # Streamlit Application (Bilingual UI, 4 Tabs, Stepper Flow)
├── requirements.txt                  # Production dependencies (streamlit, google-genai, chromadb, etc.)
├── README.md                         # Comprehensive documentation with setup and architecture
├── PROJECT_FINAL_REPORT.md           # This exhaustive project report file
├── HANDOVER.md                       # Project continuation and handover guide
├── DEPLOYMENT.md                     # Step-by-step cloud deployment manual (Docker, Render, Streamlit)
├── Dockerfile                        # Multi-stage production container definition
├── docker-compose.yml                # Microservices stack (Streamlit App + PostgreSQL)
├── .env.example                      # Template for secrets and credentials
├── .env                              # Environment configuration (excluded from git)
│
├── data/
│   ├── drought_sahayak.db            # SQLite relational database (auto-seeded on startup)
│   ├── db_config.py                  # Database environment configuration manager
│   ├── database.py                   # Unified SQLite & PostgreSQL data layer
│   ├── migrate_sqlite_to_postgres.py # Non-destructive data migration script
│   ├── seed_schemes.json             # Master verified dataset (6 categories, 8+ verified schemes)
│   ├── schemes.csv                   # CSV fallback dataset
│   └── chroma_db/                    # Local persistent ChromaDB vector store
│
├── utils/
│   ├── __init__.py                   # Package marker
│   ├── matcher.py                    # 4-tier explainable rule matching engine
│   ├── rag_engine.py                 # Grounded RAG query pipeline using Gemini 3.8 Flash
│   ├── indexer.py                    # Vector indexing pipeline (Relational -> ChromaDB)
│   ├── document_checker.py           # Document checklist & Gemini Vision multimodal inspector
│   ├── data_loader.py                # Database query layer with caching and fallback
│   ├── form_helpers.py               # Maharashtra districts, talukas, crops, and distress options
│   ├── geo_and_scheme_i18n.py        # Centralized English/Marathi translation dictionaries
│   └── validators.py                 # Schema, URL, ISO date, and farmer input validators
│
└── tests/
    ├── __init__.py                   # Test package marker
    ├── test_workflow_e2e.py          # Complete end-to-end farmer journey integration tests
    ├── test_drought_relief.py        # Tests for 6 drought relief categories and taluka filtering
    ├── test_problem_workflow.py      # Tests for 10 distress problem routing workflows
    ├── test_i18n.py                  # Tests for bilingual dictionary coverage and fallback
    ├── test_matcher.py               # Tests for rule matching, exclusion, and missing info
    ├── test_rag.py                   # Tests for ChromaDB retrieval, Gemini generation, & fallback
    ├── test_document_checker.py      # Tests for multimodal inspector, format checks, & security
    ├── test_database.py              # Tests for SQL schema, foreign keys, and seed integrity
    ├── test_db_config.py             # Tests for environment-driven database switching
    ├── test_data_loader.py           # Tests for data query filtering and caching
    └── test_validators.py            # Tests for schema, URLs, and farmer inputs
```

---

## 6. 🌾 The 6 Official Maharashtra Drought Relief Categories

Yojna Setu AI categorizes all state and central relief interventions into 6 targeted domains:

1. **Crop Damage Compensation & Insurance:**
   - *Pradhan Mantri Fasal Bima Yojana (PMFBY)* — 72-hour localized loss reporting, post-harvest losses, localized drought coverage.
   - *State Disaster Response Fund (SDRF / NDRF)* — Input subsidy relief directly credited for >33% crop loss in officially notified drought talukas.
2. **Water Supply & Tanker Assistance:**
   - *Maharashtra Government Tanker Deployment Protocol* — Free drinking water supply via government-requisitioned tankers to drought-hit villages with acute groundwater depletion.
3. **Livestock Fodder & Cattle Camps (*Chara Chhavani*):**
   - *Maharashtra Cattle Camp & Fodder Subsidy Scheme* — Subsidized green/dry fodder distribution and operational cattle shelters to protect livestock during extreme dry spells.
4. **Agricultural Loan Restructuring & Recovery Stay:**
   - *Maharashtra State Drought Crop Loan Restructuring & Recovery Moratorium* — Stay on coercive recovery, conversion of short-term crop loans to medium-term loans (3–5 years) with a 1-year moratorium.
5. **Electricity Concessions & Power Supply for Agriculture:**
   - *Maharashtra Agricultural Power Concession in Drought Zones* — Concessional agricultural pump tariff and exemption/deferment of electricity bill recovery during declared drought seasons.
6. **Student Educational Fee Waivers & Land Revenue Exemption:**
   - *Drought-Hit Farmer Wards Exam & Tuition Fee Waiver Scheme* — 100% waiver of school and college examination fees for children of farmers in declared drought talukas, plus remission of land revenue (*Shet Sara*).

---

## 7. 🧪 Verification & Quality Assurance (Testing Report)

The system is validated through an extensive test suite executed via `pytest`.

### Test Summary:
- **Total Test Cases:** 93
- **Passed:** 92
- **Skipped:** 1 (optional placeholder test)
- **Failed:** 0
- **Test Execution Command:** `.\venv\Scripts\python -m pytest -v`

### Coverage Breakdown:
1. **End-to-End Workflow (`test_workflow_e2e.py`):** Simulates the entire farmer lifecycle from input setup in Beed district, through 4-tier matching, explainable rationale, document checklists, and grounded RAG synthesis.
2. **Bilingual Localization (`test_i18n.py`):** Verifies that all 10 problem cards, 6 categories, stepper keys, and recommendation headers have 100% coverage in both English and Marathi.
3. **Relief Category Routing (`test_problem_workflow.py` & `test_drought_relief.py`):** Validates that farmer selections correctly route to verified schemes without cross-category pollution.
4. **Multimodal Document Inspection (`test_document_checker.py`):** Tests file size limits (5MB), unsupported formats (.exe, .pdf, .bmp), in-memory buffers, and mock AI responses.
5. **Database & Configuration Integrity (`test_database.py`, `test_db_config.py`):** Verifies table creation, foreign keys, cascading constraints, and environment switching between SQLite and PostgreSQL.

---

## 8. 💡 How to Run and Demonstrate the Application

### 1. Local Development Launch
```bash
# Activate virtual environment
.\venv\Scripts\activate

# Run test suite
python -m pytest -v

# Start the Streamlit application
streamlit run app.py
```
Open **`http://localhost:8501`** in any web browser.

### 2. Environment Configuration (.env)
```ini
# Google Gemini API Key for Grounded RAG & Multimodal Vision
GEMINI_API_KEY=AIzaSy...your_gemini_api_key_here

# Database Selection: 'sqlite' or 'postgres'
DB_TYPE=sqlite
```

---

## 9. 🚀 Future Roadmap & Real-World Impact

1. **WhatsApp & SMS Bot Deployment:** Enable farmers to interact via simple WhatsApp messages or IVR voice calls using Twilio/Gupshup APIs.
2. **Automated Satellite Drought Index (NDVI/SMI):** Integrate ISRO Bhuvan or Sentinel-2 satellite data to auto-detect localized drought stress at the village level.
3. **Direct Grievance Escalation:** Connect directly to the Maharashtra *Aaple Sarkar* grievance portal to automatically register unresolved insurance claims.

---

## 10. 📝 Conclusion

**Yojna Setu AI** demonstrates how modern Generative AI, when bound by strict anti-hallucination guardrails, explainable decision engines, and privacy-first multimodal vision, can become a life-saving tool for rural farmers. By transforming fragmented bureaucratic government orders into actionable, bilingual, and transparent assistance, the project serves as a model for public-interest AI engineering.
