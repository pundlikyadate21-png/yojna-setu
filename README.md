# 🌾 Yojna Setu AI (योजना सेतू)
### *Bridging Maharashtra's Farmers to Drought Relief & Government Schemes via Explainable Agentic AI*

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit%201.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/AI%20Engine-Gemini%202.5%20Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com/)
[![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-fc60a8?style=for-the-badge&logo=databricks&logoColor=white)](https://www.trychroma.com/)
[![Dual DB](https://img.shields.io/badge/Database-SQLite%20%7C%20PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

<br/>

[✨ Features](#-key-features) • [🚀 Quickstart](#-interactive-quickstart-guide) • [🏛️ System Architecture](#-system-architecture) • [🌾 Relief Categories](#-maharashtra-drought-relief-framework) • [🧪 Testing](#-test-suite--quality-assurance) • [🛡️ Ethical AI](#-responsible-ai--ethical-guardrails)

</div>

---

<div align="center">
  <img src="assets/screenshots/hero_preview.png" alt="Yojna Setu AI Dashboard Hero" width="92%" style="border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); border: 1px solid rgba(74, 222, 128, 0.3);" />
</div>

<br/>

> ⚠️ **Student Academic Prototype Disclaimer:** This platform is an educational engineering initiative. It does **not** determine official government eligibility nor disburse monetary funds. All determinations must be confirmed with local Talathi, Tehsil authorities, or official portals ([mahadbt.maharashtra.gov.in](https://mahadbt.maharashtra.gov.in)).

---

## 📖 Table of Contents

- [📌 The Challenge & Solution](#-the-challenge--solution)
- [✨ Key Features](#-key-features)
- [🖥️ UI & Glassmorphism Design System](#️-ui--glassmorphism-design-system)
- [🏛️ System Architecture](#-system-architecture)
- [🌾 Maharashtra Drought Relief Framework](#-maharashtra-drought-relief-framework)
- [🚀 Interactive Quickstart Guide](#-interactive-quickstart-guide)
  - [Option A: Local Virtualenv (Fastest)](#option-a-local-virtualenv-fastest)
  - [Option B: Docker & Docker Compose](#option-b-docker--docker-compose)
- [🗄️ Dual Database Architecture](#️-dual-database-architecture)
- [🧪 Test Suite & Quality Assurance](#-test-suite--quality-assurance)
- [📂 Project Directory Structure](#-project-directory-structure)
- [🛡️ Responsible AI & Ethical Guardrails](#-responsible-ai--ethical-guardrails)
- [🤝 Contributing & License](#-contributing--license)

---

## 📌 The Challenge & Solution

| The Ground Reality for Farmers | How Yojna Setu Solves It |
|---|---|
| **Bureaucratic Labyrinth:** Over 20+ distinct schemes across departments with complex Government Resolutions (GRs). | **Single Unified Dashboard:** One streamlined 3-step farmer intake wizard in Marathi & English. |
| **Opaque Eligibility Rules:** Rejections without explanations; confusion regarding 7/12 land records and 33% crop loss thresholds. | **Transparent Rule Matcher:** Clear bullet-pointed **"Why this Scheme Matched"** rationale with zero false promises. |
| **Scattered Documents:** Farmers reach government centers only to find they are missing 1 critical document. | **Readiness Checklist & Multimodal OCR:** Real-time certificate completeness tracker and AI document validation. |
| **Generic Chatbot Hallucinations:** Commercial AI inventing imaginary deadlines or subsidy amounts. | **Strictly Grounded RAG:** Local vector index (ChromaDB) answering queries strictly with official GR citations. |

---

## ✨ Key Features

<details open>
<summary><b>1. 🎯 Explainable Scheme Matching Engine (<code>utils/matcher.py</code>)</b></summary>
<br/>

- **Precise District & Taluka Filtering:** Evaluates drought-notified zones across Maharashtra (Marathwada, Vidarbha, Western Maharashtra).
- **Multi-Factor Logic:** Considers land holding size, crop types (Cotton, Soyabean, Sugarcane, Pulses), distress category, and PMFBY insurance status.
- **Actionable Gap Analysis:** Automatically compiles a missing document and prerequisite checklist (e.g., e-KYC, KCC statement, Talathi Panchnama).
</details>

<details open>
<summary><b>2. 🤖 Grounded RAG AI Assistant (<code>utils/rag_engine.py</code>)</b></summary>
<br/>

- **Powered by Gemini 2.5 Flash & ChromaDB:** Performs dense semantic passage retrieval over official Maharashtra Government Resolutions and circulars.
- **Hallucination Prevention:** Fallback rules ensure that if an answer is not backed by stored documents, the system refuses to guess and redirects the user to official helpline 155261 / 1800-120-8040.
- **Bilingual Response Generation:** Instant fluent support in both Marathi (मराठी) and English.
</details>

<details>
<summary><b>3. 📋 Document Readiness & Multimodal Vision Inspector (<code>utils/document_checker.py</code>)</b></summary>
<br/>

- **Essential Certificate Tracking:** Interactive status management for 7/12 Extract, 8-A Form, Aadhaar, Bank Passbook, Sowing Declaration, and Soil Health Cards.
- **Privacy-First In-Memory OCR:** Multimodal document validation using Gemini Vision. Files are analyzed strictly in RAM and never written to disk or third-party storage.
</details>

<details>
<summary><b>4. 🗄️ Resilient Dual Database Layer (<code>data/database.py</code>)</b></summary>
<br/>

- **Zero-Setup SQLite:** Instant local execution without external service dependencies.
- **Production PostgreSQL:** Seamless 1-switch activation via `DATABASE_URL` or `DB_TYPE=postgres` with included automated migration utility (`migrate_sqlite_to_postgres.py`).
</details>

---

## 🖥️ UI & Glassmorphism Design System

Yojna Setu AI features an **executive-grade Glassmorphism interface**:
- **Palette:** Deep Forest Midnight (`#0a1628`, `#0d2137`), Vibrant Emerald Green (`#22c55e`, `#10b981`), and Harvest Gold (`#f59e0b`).
- **Frosted Acrylic Cards:** `backdrop-filter: blur(16px)` with layered translucent borders (`rgba(134, 239, 172, 0.15)`).
- **Fluid Micro-Animations:** Responsive hover elevations, glowing status badges, pulsing alerts, and smooth interactive tabs.
- **Native Dual Theme Alignment:** Fully synchronized Streamlit theme and custom CSS tokens.

<div align="center">
  <img src="assets/screenshots/schemes_dashboard.png" alt="Glassmorphism Schemes Dashboard" width="92%" style="border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); border: 1px solid rgba(74, 222, 128, 0.3);" />
</div>

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    subgraph UI ["🖥️ Streamlit Presentation Layer (app.py)"]
        WIZ["🌾 3-Step Farmer Intake Wizard"]
        EXP["📊 Drought Relief Explorer"]
        RAG_UI["🤖 Grounded AI Chat (Marathi / Eng)"]
        DOC_UI["📋 Document Readiness & OCR"]
        ADM["🗄️ Scheme Database Browser"]
    end

    subgraph CORE ["⚙️ Core Intelligence Engines"]
        MATCHER["🎯 Rule-Based Matching Engine\n(utils/matcher.py)"]
        RAG["🔍 RAG Retrieval Engine\n(utils/rag_engine.py)"]
        VISION["👁️ Multimodal Doc Inspector\n(utils/document_checker.py)"]
    end

    subgraph DATA ["💾 Dual Data & Knowledge Tier"]
        SQLITE[("🪶 SQLite DB\ndrought_sahayak.db")]
        PG[("🐘 PostgreSQL\n(Production Cloud)")]
        CHROMA[("🔮 ChromaDB Vector Store\ndata/chroma_db")]
        SEEDS["📄 Verified Scheme Knowledge Base\n(seed_schemes.json)"]
    end

    subgraph LLM ["⚡ External AI APIs"]
        GEMINI["🌐 Google Gemini 2.5 Flash\n(Chat & Vision Embeddings)"]
    end

    WIZ --> MATCHER
    EXP --> MATCHER
    RAG_UI --> RAG
    DOC_UI --> VISION

    MATCHER --> SQLITE
    MATCHER --> PG
    RAG --> CHROMA
    RAG --> GEMINI
    VISION --> GEMINI
    SEEDS --> SQLITE
    SEEDS --> CHROMA
```

---

## 🌾 Maharashtra Drought Relief Framework

The application models all **6 primary drought-relief intervention categories** defined under official Government of Maharashtra frameworks:

```
├── 1. 🏦 Agricultural Loan Restructuring & Recovery Stay
│      ├── Conversion of short-term crop loans to medium-term (3 to 5 years)
│      ├── 1-Year interest moratorium & waiver of penalty interests
│      └── Stay on recovery proceedings (SLBC & State GR guidelines)
│
├── 2. ⚡ Agricultural Pump Electricity Tariff Concessions
│      ├── 33% to 100% current billing waiver in notified drought blocks
│      └── Strict stay against disconnection of agricultural power feeders (MSEDCL)
│
├── 3. 🌾 PMFBY Crop Insurance & SDRF / NDRF Compensation
│      ├── 72-Hour localized claim notification window
│      ├── Joint Revenue-Agriculture-Talathi Panchnama
│      └── Direct Bank Transfer (DBT) input subsidies for >33% crop damage
│
├── 4. 📚 Land Revenue Waiver & Student Exam Fee Relief
│      ├── Suspension of land revenue collection (Shetshara / शेतसारा)
│      └── Full examination fee waiver for school & college students in drought talukas
│
├── 5. 🛠️ MGNREGA Works & Water Conservation
│      ├── Expansion to 150 days guaranteed wage employment per household
│      └── Accelerated priority for Farm Ponds (Shet-tale) and compartment bunding
│
└── 6. 💧 Fodder Camps (Chara Chhavani) & Drinking Water Relief
       ├── Free cattle fodder supply or per-animal daily allowance
       └── Government deployment of emergency drinking water tankers
```

---

## 🚀 Interactive Quickstart Guide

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
Open `.env` in any text editor and add your free Google Gemini API key:
```ini
GEMINI_API_KEY=your_gemini_api_key_here
DB_TYPE=sqlite
```
*(Get a free key from [Google AI Studio](https://aistudio.google.com/)).*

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

## 🗄️ Dual Database Architecture

Yojna Setu AI includes an adaptive database adapter (`data/database.py`):

| Setting | `DB_TYPE=sqlite` (Default) | `DB_TYPE=postgres` (Production) |
|---|---|---|
| **Best For** | Development, testing, offline use | Supabase, Neon, AWS RDS, Render, Railway |
| **Setup Time** | 0 seconds (pre-seeded SQLite) | 1 click via connection string |
| **Connection** | Local file: `data/drought_sahayak.db` | `DATABASE_URL=postgresql://user:pass@host:5432/db` |

### To Migrate from SQLite to PostgreSQL:
```bash
python data/migrate_sqlite_to_postgres.py
```

---

## 🧪 Test Suite & Quality Assurance

Yojna Setu AI follows rigorous test-driven validation with comprehensive coverage across all core modules:

```bash
pytest -v
```

<details open>
<summary><b>Test Suite Breakdown (42 Test Cases)</b></summary>
<br/>

```
tests/test_data_loader.py        (5 tests)  ✔ DataFrame fallback, verified queries, criteria filters
tests/test_database.py           (4 tests)  ✔ Schema creation, seeding, full joins, verified-only queries
tests/test_db_config.py          (4 tests)  ✔ Environment configuration parsing & PostgreSQL detection
tests/test_document_checker.py   (3 tests)  ✔ Document analysis, prompt structure, no-API fallback
tests/test_drought_relief.py     (7 tests)  ✔ All 6 categories, verified, unverified, expired, taluka matching
tests/test_matcher.py            (6 tests)  ✔ Rule matching, missing info, no-match, exclusions, disclaimers
tests/test_rag.py                (4 tests)  ✔ Vector context retrieval, grounded generation, fallback mode
tests/test_validators.py         (6 tests)  ✔ URL patterns, ISO dates, schema checks, farmer input checks
tests/test_workflow_e2e.py       (3 tests)  ✔ Full farmer journey, no-match handling, migration dry run
============================= 42 passed in ~7.8s =============================
```
</details>

---

## 📂 Project Directory Structure

```
yojna-setu/
├── app.py                         # Main Streamlit web application & Glassmorphism UI
├── requirements.txt               # Pinned project dependencies
├── Dockerfile                     # Containerization build recipe
├── docker-compose.yml             # Container orchestration config
├── .env.example                   # Template for environment configuration
├── .gitignore                     # Git exclusion rules (safeguards .env and caches)
│
├── .streamlit/
│   └── config.toml                # Synchronized dark theme & server configuration
│
├── assets/
│   ├── farmer_hero.jpg            # High-resolution hero banner
│   ├── disclaimer.md              # Mandatory legal & academic disclaimer
│   └── screenshots/               # UI preview screenshots for documentation
│       ├── hero_preview.png
│       └── schemes_dashboard.png
│
├── data/
│   ├── database.py                # Dual SQLite / PostgreSQL database abstraction
│   ├── db_config.py               # Dynamic database configuration loader
│   ├── drought_sahayak.db         # Pre-seeded SQLite database file
│   ├── migrate_sqlite_to_postgres.py # SQLite to PostgreSQL safe migration utility
│   ├── schemes.csv                # Tabular scheme metadata
│   ├── seed_schemes.json          # Master verified knowledge base
│   └── chroma_db/                 # Persistent local ChromaDB vector collection
│
├── utils/
│   ├── matcher.py                 # Transparent rule-based scheme matching engine
│   ├── rag_engine.py              # Semantic retrieval & grounded Gemini response generator
│   ├── indexer.py                 # Vector embedding & ChromaDB indexing pipeline
│   ├── document_checker.py        # Checklist management & Multimodal Vision OCR
│   ├── data_loader.py             # Resilient data loading fallback pipeline
│   └── validators.py              # Input schema sanitization and verification helpers
│
└── tests/                         # Pytest test suite (42 unit, integration, and E2E tests)
    ├── test_matcher.py
    ├── test_rag.py
    ├── test_database.py
    ├── test_document_checker.py
    ├── test_drought_relief.py
    ├── test_data_loader.py
    ├── test_validators.py
    ├── test_db_config.py
    └── test_workflow_e2e.py
```

---

## 🛡️ Responsible AI & Ethical Guardrails

- 🚫 **Zero Hallucination Tolerance:** The RAG assistant refuses to fabricate criteria, figures, or dates. If knowledge base coverage is absent, it immediately defers to official government channels.
- 🔒 **Zero Data Retention:** Uploaded certificates for OCR inspection are analyzed in volatile memory and destroyed immediately upon response.
- 🔍 **Transparent Reasoning:** Every match specifies exactly *why* a farmer qualifies based on land size, location, and distress category.
- ⚠️ **Continuous Disclaimer Placement:** The platform never guarantees funds or mimics legal administrative sanction.

---

## 🤝 Contributing & License

Contributions are welcome! Please feel free to submit a Pull Request or open an Issue.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'feat: Add AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">
  <b>Built with ❤️ for the farming community of Maharashtra.</b><br/>
  <i>शेतकरी सुखी तर जग सुखी.</i>
</div>
