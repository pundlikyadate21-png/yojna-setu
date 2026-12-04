# ðŸŒ¾ Yojna Setu AI (à¤¯à¥‹à¤œà¤¨à¤¾ à¤¸à¥‡à¤¤à¥‚)
### *Bridging Maharashtra's Farmers to Drought Relief & Government Schemes via Explainable Agentic AI*

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit%201.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/AI%20Engine-Groq%20LLM-F55036?style=for-the-badge&logo=groq&logoColor=white)](https://console.groq.com/)
[![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-fc60a8?style=for-the-badge&logo=databricks&logoColor=white)](https://www.trychroma.com/)
[![Dual DB](https://img.shields.io/badge/Database-SQLite%20%7C%20PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

<br/>

[âœ¨ Features](#-key-features) â€¢ [ðŸš€ Quickstart](#-interactive-quickstart-guide) â€¢ [ðŸ›ï¸ System Architecture](#-system-architecture) â€¢ [ðŸŒ¾ Relief Categories](#-maharashtra-drought-relief-framework) â€¢ [ðŸ§ª Testing](#-test-suite--quality-assurance) â€¢ [ðŸ›¡ï¸ Ethical AI](#-responsible-ai--ethical-guardrails)

</div>

---

<div align="center">
  <img src="assets/screenshots/hero_preview.png" alt="Yojna Setu AI Dashboard Hero" width="92%" style="border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); border: 1px solid rgba(74, 222, 128, 0.3);" />
</div>

<br/>

> âš ï¸ **Student Academic Prototype Disclaimer:** This platform is an educational engineering initiative. It does **not** determine official government eligibility nor disburse monetary funds. All determinations must be confirmed with local Talathi, Tehsil authorities, or official portals ([mahadbt.maharashtra.gov.in](https://mahadbt.maharashtra.gov.in)).

---

## ðŸ“– Table of Contents

- [ðŸ“Œ The Challenge & Solution](#-the-challenge--solution)
- [âœ¨ Key Features](#-key-features)
- [ðŸ–¥ï¸ UI & Glassmorphism Design System](#ï¸-ui--glassmorphism-design-system)
- [ðŸ›ï¸ System Architecture](#-system-architecture)
- [ðŸŒ¾ Maharashtra Drought Relief Framework](#-maharashtra-drought-relief-framework)
- [ðŸš€ Interactive Quickstart Guide](#-interactive-quickstart-guide)
  - [Option A: Local Virtualenv (Fastest)](#option-a-local-virtualenv-fastest)
  - [Option B: Docker & Docker Compose](#option-b-docker--docker-compose)
- [ðŸ—„ï¸ Dual Database Architecture](#ï¸-dual-database-architecture)
- [ðŸ§ª Test Suite & Quality Assurance](#-test-suite--quality-assurance)
- [ðŸ“‚ Project Directory Structure](#-project-directory-structure)
- [ðŸ›¡ï¸ Responsible AI & Ethical Guardrails](#-responsible-ai--ethical-guardrails)
- [ðŸ¤ Contributing & License](#-contributing--license)

---

## ðŸ“Œ The Challenge & Solution

| The Ground Reality for Farmers | How Yojna Setu Solves It |
|---|---|
| **Bureaucratic Labyrinth:** Over 20+ distinct schemes across departments with complex Government Resolutions (GRs). | **Single Unified Dashboard:** One streamlined 3-step farmer intake wizard in Marathi & English. |
| **Opaque Eligibility Rules:** Rejections without explanations; confusion regarding 7/12 land records and 33% crop loss thresholds. | **Transparent Rule Matcher:** Clear bullet-pointed **"Why this Scheme Matched"** rationale with zero false promises. |
| **Scattered Documents:** Farmers reach government centers only to find they are missing 1 critical document. | **Readiness Checklist & Multimodal OCR:** Real-time certificate completeness tracker and AI document validation. |
| **Generic Chatbot Hallucinations:** Commercial AI inventing imaginary deadlines or subsidy amounts. | **Strictly Grounded RAG:** Local vector index (ChromaDB) answering queries strictly with official GR citations. |

---

## âœ¨ Key Features

<details open>
<summary><b>1. ðŸŽ¯ Explainable Scheme Matching Engine (<code>utils/matcher.py</code>)</b></summary>
<br/>

- **Precise District & Taluka Filtering:** Evaluates drought-notified zones across Maharashtra (Marathwada, Vidarbha, Western Maharashtra).
- **Multi-Factor Logic:** Considers land holding size, crop types (Cotton, Soyabean, Sugarcane, Pulses), distress category, and PMFBY insurance status.
- **Actionable Gap Analysis:** Automatically compiles a missing document and prerequisite checklist (e.g., e-KYC, KCC statement, Talathi Panchnama).
</details>

<details open>
<summary><b>2. ðŸ¤– Grounded RAG AI Assistant (<code>utils/rag_engine.py</code>)</b></summary>
<br/>

- **Powered by Groq LLM & ChromaDB:** Performs dense semantic passage retrieval over official Maharashtra Government Resolutions and circulars.
- **Hallucination Prevention:** Fallback rules ensure that if an answer is not backed by stored documents, the system refuses to guess and redirects the user to official helpline 155261 / 1800-120-8040.
- **Bilingual Response Generation:** Instant fluent support in both Marathi (à¤®à¤°à¤¾à¤ à¥€) and English.
</details>

<details>
<summary><b>3. ðŸ“‹ Document Readiness & Multimodal Vision Inspector (<code>utils/document_checker.py</code>)</b></summary>
<br/>

- **Essential Certificate Tracking:** Interactive status management for 7/12 Extract, 8-A Form, Aadhaar, Bank Passbook, Sowing Declaration, and Soil Health Cards.
- **Privacy-First In-Memory OCR:** Multimodal document validation using Groq Vision. Files are analyzed strictly in RAM and never written to disk or third-party storage.
</details>

<details>
<summary><b>4. ðŸ—„ï¸ Resilient Dual Database Layer (<code>data/database.py</code>)</b></summary>
<br/>

- **Zero-Setup SQLite:** Instant local execution without external service dependencies.
- **Production PostgreSQL:** Seamless 1-switch activation via `DATABASE_URL` or `DB_TYPE=postgres` with included automated migration utility (`migrate_sqlite_to_postgres.py`).
</details>

---

## ðŸ–¥ï¸ UI & Glassmorphism Design System

Yojna Setu AI features an **executive-grade Glassmorphism interface**:
- **Palette:** Deep Forest Midnight (`#0a1628`, `#0d2137`), Vibrant Emerald Green (`#22c55e`, `#10b981`), and Harvest Gold (`#f59e0b`).
- **Frosted Acrylic Cards:** `backdrop-filter: blur(16px)` with layered translucent borders (`rgba(134, 239, 172, 0.15)`).
- **Fluid Micro-Animations:** Responsive hover elevations, glowing status badges, pulsing alerts, and smooth interactive tabs.
- **Native Dual Theme Alignment:** Fully synchronized Streamlit theme and custom CSS tokens.

<div align="center">
  <img src="assets/screenshots/schemes_dashboard.png" alt="Glassmorphism Schemes Dashboard" width="92%" style="border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); border: 1px solid rgba(74, 222, 128, 0.3);" />
</div>

---

## ðŸ›ï¸ System Architecture

```mermaid
flowchart TD
    subgraph UI ["ðŸ–¥ï¸ Streamlit Presentation Layer (app.py)"]
        WIZ["ðŸŒ¾ 3-Step Farmer Intake Wizard"]
        EXP["ðŸ“Š Drought Relief Explorer"]
        RAG_UI["ðŸ¤– Grounded AI Chat (Marathi / Eng)"]
        DOC_UI["ðŸ“‹ Document Readiness & OCR"]
        ADM["ðŸ—„ï¸ Scheme Database Browser"]
    end

    subgraph CORE ["âš™ï¸ Core Intelligence Engines"]
        MATCHER["ðŸŽ¯ Rule-Based Matching Engine\n(utils/matcher.py)"]
        RAG["ðŸ” RAG Retrieval Engine\n(utils/rag_engine.py)"]
        VISION["ðŸ‘ï¸ Multimodal Doc Inspector\n(utils/document_checker.py)"]
    end

    subgraph DATA ["ðŸ’¾ Dual Data & Knowledge Tier"]
        SQLITE[("ðŸª¶ SQLite DB\nyojna_setu.db")]
        PG[("ðŸ˜ PostgreSQL\n(Production Cloud)")]
        CHROMA[("ðŸ”® ChromaDB Vector Store\ndata/chroma_db")]
        SEEDS["ðŸ“„ Verified Scheme Knowledge Base\n(seed_schemes.json)"]
    end

    subgraph LLM ["âš¡ External AI APIs"]
        GROQ["?? Groq LLM
(Chat & Vision)"]
    end

    WIZ --> MATCHER
    EXP --> MATCHER
    RAG_UI --> RAG
    DOC_UI --> VISION

    MATCHER --> SQLITE
    MATCHER --> PG
    RAG --> CHROMA
    RAG --> GROQ
    VISION --> GROQ
    SEEDS --> SQLITE
    SEEDS --> CHROMA
```

---

## ðŸŒ¾ Maharashtra Drought Relief Framework

The application models all **6 primary drought-relief intervention categories** defined under official Government of Maharashtra frameworks:

```
â”œâ”€â”€ 1. ðŸ¦ Agricultural Loan Restructuring & Recovery Stay
â”‚      â”œâ”€â”€ Conversion of short-term crop loans to medium-term (3 to 5 years)
â”‚      â”œâ”€â”€ 1-Year interest moratorium & waiver of penalty interests
â”‚      â””â”€â”€ Stay on recovery proceedings (SLBC & State GR guidelines)
â”‚
â”œâ”€â”€ 2. âš¡ Agricultural Pump Electricity Tariff Concessions
â”‚      â”œâ”€â”€ 33% to 100% current billing waiver in notified drought blocks
â”‚      â””â”€â”€ Strict stay against disconnection of agricultural power feeders (MSEDCL)
â”‚
â”œâ”€â”€ 3. ðŸŒ¾ PMFBY Crop Insurance & SDRF / NDRF Compensation
â”‚      â”œâ”€â”€ 72-Hour localized claim notification window
â”‚      â”œâ”€â”€ Joint Revenue-Agriculture-Talathi Panchnama
â”‚      â””â”€â”€ Direct Bank Transfer (DBT) input subsidies for >33% crop damage
â”‚
â”œâ”€â”€ 4. ðŸ“š Land Revenue Waiver & Student Exam Fee Relief
â”‚      â”œâ”€â”€ Suspension of land revenue collection (Shetshara / à¤¶à¥‡à¤¤à¤¸à¤¾à¤°à¤¾)
â”‚      â””â”€â”€ Full examination fee waiver for school & college students in drought talukas
â”‚
â”œâ”€â”€ 5. ðŸ› ï¸ MGNREGA Works & Water Conservation
â”‚      â”œâ”€â”€ Expansion to 150 days guaranteed wage employment per household
â”‚      â””â”€â”€ Accelerated priority for Farm Ponds (Shet-tale) and compartment bunding
â”‚
â””â”€â”€ 6. ðŸ’§ Fodder Camps (Chara Chhavani) & Drinking Water Relief
       â”œâ”€â”€ Free cattle fodder supply or per-animal daily allowance
       â””â”€â”€ Government deployment of emergency drinking water tankers
```

---

## ðŸš€ Interactive Quickstart Guide

### Option A: Local Virtualenv (Fastest)

<details open>
<summary><b>Click to expand step-by-step instructions</b></summary>
<br/>

**1. Clone the repository:**
```bash
git clone https://github.com/pundlikyadate21-png/yojna-setu.git
cd yojna-setu
```

**2. Create and activate a Python virtual environment:**
```bash
# Windows PowerShell / CMD:
python -m venv venv
venv\Scripts\activate

# macOS / Linux:
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**4. Set up environment variables:**
```bash
# Copy example configuration
cp .env.example .env
```
Open `.env` in any text editor and add your free Google Groq API key:
```ini
GROQ_API_KEY=your_groq_api_key_here
DB_TYPE=sqlite
```
*(Get a free key from [Google AI Studio](https://console.groq.com/)).*

**5. Launch the Streamlit application:**
```bash
streamlit run app.py
```
Visit **[http://localhost:8501](http://localhost:8501)** in your web browser.

</details>

---

### Option B: Docker & Docker Compose

<details>
<summary><b>Click to expand containerized setup instructions</b></summary>
<br/>

**1. Build and run using Docker Compose:**
```bash
docker-compose up --build -d
```

**2. Check running container status:**
```bash
docker ps
```

**3. Open the app:**
Navigate to `http://localhost:8501`.

</details>

---

## ðŸ—„ï¸ Dual Database Architecture

Yojna Setu AI includes an adaptive database adapter (`data/database.py`):

| Setting | `DB_TYPE=sqlite` (Default) | `DB_TYPE=postgres` (Production) |
|---|---|---|
| **Best For** | Development, testing, offline use | Supabase, Neon, AWS RDS, Render, Railway |
| **Setup Time** | 0 seconds (pre-seeded SQLite) | 1 click via connection string |
| **Connection** | Local file: `data/yojna_setu.db` | `DATABASE_URL=postgresql://user:pass@host:5432/db` |

### To Migrate from SQLite to PostgreSQL:
```bash
python data/migrate_sqlite_to_postgres.py
```

---

## ðŸ§ª Test Suite & Quality Assurance

Yojna Setu AI follows rigorous test-driven validation with comprehensive coverage across all core modules:

```bash
pytest -v
```

<details open>
<summary><b>Test Suite Breakdown (42 Test Cases)</b></summary>
<br/>

```
tests/test_data_loader.py        (5 tests)  âœ” DataFrame fallback, verified queries, criteria filters
tests/test_database.py           (4 tests)  âœ” Schema creation, seeding, full joins, verified-only queries
tests/test_db_config.py          (4 tests)  âœ” Environment configuration parsing & PostgreSQL detection
tests/test_document_checker.py   (3 tests)  âœ” Document analysis, prompt structure, no-API fallback
tests/test_drought_relief.py     (7 tests)  âœ” All 6 categories, verified, unverified, expired, taluka matching
tests/test_matcher.py            (6 tests)  âœ” Rule matching, missing info, no-match, exclusions, disclaimers
tests/test_rag.py                (4 tests)  âœ” Vector context retrieval, grounded generation, fallback mode
tests/test_validators.py         (6 tests)  âœ” URL patterns, ISO dates, schema checks, farmer input checks
tests/test_workflow_e2e.py       (3 tests)  âœ” Full farmer journey, no-match handling, migration dry run
============================= 42 passed in ~7.8s =============================
```
</details>

---

## ðŸ“‚ Project Directory Structure

```
yojna-setu/
â”œâ”€â”€ app.py                         # Main Streamlit web application & Glassmorphism UI
â”œâ”€â”€ requirements.txt               # Pinned project dependencies
â”œâ”€â”€ Dockerfile                     # Containerization build recipe
â”œâ”€â”€ docker-compose.yml             # Container orchestration config
â”œâ”€â”€ .env.example                   # Template for environment configuration
â”œâ”€â”€ .gitignore                     # Git exclusion rules (safeguards .env and caches)
â”‚
â”œâ”€â”€ .streamlit/
â”‚   â””â”€â”€ config.toml                # Synchronized dark theme & server configuration
â”‚
â”œâ”€â”€ assets/
â”‚   â”œâ”€â”€ farmer_hero.jpg            # High-resolution hero banner
â”‚   â”œâ”€â”€ disclaimer.md              # Mandatory legal & academic disclaimer
â”‚   â””â”€â”€ screenshots/               # UI preview screenshots for documentation
â”‚       â”œâ”€â”€ hero_preview.png
â”‚       â””â”€â”€ schemes_dashboard.png
â”‚
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ database.py                # Dual SQLite / PostgreSQL database abstraction
â”‚   â”œâ”€â”€ db_config.py               # Dynamic database configuration loader
â”‚   â”œâ”€â”€ yojna_setu.db         # Pre-seeded SQLite database file
â”‚   â”œâ”€â”€ migrate_sqlite_to_postgres.py # SQLite to PostgreSQL safe migration utility
â”‚   â”œâ”€â”€ schemes.csv                # Tabular scheme metadata
â”‚   â”œâ”€â”€ seed_schemes.json          # Master verified knowledge base
â”‚   â””â”€â”€ chroma_db/                 # Persistent local ChromaDB vector collection
â”‚
â”œâ”€â”€ utils/
â”‚   â”œâ”€â”€ matcher.py                 # Transparent rule-based scheme matching engine
â”‚   â”œâ”€â”€ rag_engine.py              # Semantic retrieval & grounded Groq response generator
â”‚   â”œâ”€â”€ indexer.py                 # Vector embedding & ChromaDB indexing pipeline
â”‚   â”œâ”€â”€ document_checker.py        # Checklist management & Multimodal Vision OCR
â”‚   â”œâ”€â”€ data_loader.py             # Resilient data loading fallback pipeline
â”‚   â””â”€â”€ validators.py              # Input schema sanitization and verification helpers
â”‚
â””â”€â”€ tests/                         # Pytest test suite (42 unit, integration, and E2E tests)
    â”œâ”€â”€ test_matcher.py
    â”œâ”€â”€ test_rag.py
    â”œâ”€â”€ test_database.py
    â”œâ”€â”€ test_document_checker.py
    â”œâ”€â”€ test_drought_relief.py
    â”œâ”€â”€ test_data_loader.py
    â”œâ”€â”€ test_validators.py
    â”œâ”€â”€ test_db_config.py
    â””â”€â”€ test_workflow_e2e.py
```

---

## ðŸ›¡ï¸ Responsible AI & Ethical Guardrails

- ðŸš« **Zero Hallucination Tolerance:** The RAG assistant refuses to fabricate criteria, figures, or dates. If knowledge base coverage is absent, it immediately defers to official government channels.
- ðŸ”’ **Zero Data Retention:** Uploaded certificates for OCR inspection are analyzed in volatile memory and destroyed immediately upon response.
- ðŸ” **Transparent Reasoning:** Every match specifies exactly *why* a farmer qualifies based on land size, location, and distress category.
- âš ï¸ **Continuous Disclaimer Placement:** The platform never guarantees funds or mimics legal administrative sanction.

---

## ðŸ¤ Contributing & License

Contributions are welcome! Please feel free to submit a Pull Request or open an Issue.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'feat: Add AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">
  <b>Built with â¤ï¸ for the farming community of Maharashtra.</b><br/>
  <i>à¤¶à¥‡à¤¤à¤•à¤°à¥€ à¤¸à¥à¤–à¥€ à¤¤à¤° à¤œà¤— à¤¸à¥à¤–à¥€.</i>
</div>
