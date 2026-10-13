# 🚀 Yojna Setu AI — Production Deployment Guide

This guide details how to deploy **Yojna Setu AI** to production with PostgreSQL database support, secure environment variable configuration, and Docker containerization.

---

## 📋 Table of Contents
1. [Architecture & Storage Strategy](#1-architecture--storage-strategy)
2. [Environment Variables Configuration](#2-environment-variables-configuration)
3. [Deployment Option A: Streamlit Community Cloud + Cloud PostgreSQL](#3-deployment-option-a-streamlit-community-cloud--cloud-postgresql-free)
4. [Deployment Option B: Docker & Docker Compose (One-Click Stack)](#4-deployment-option-b-docker--docker-compose-one-click-stack)
5. [Deployment Option C: Render / Railway PaaS](#5-deployment-option-c-render--railway-paas)
6. [Data Migration: SQLite to PostgreSQL](#6-data-migration-sqlite-to-postgresql)
7. [Security & Ethical Data Policy](#7-security--ethical-data-policy)

---

## 1. 🏗️ Architecture & Storage Strategy

Yojna Setu AI is architected with a **Dual-Engine Database Layer**:

```
                               ┌─────────────────────────────┐
                               │   Streamlit Web Interface   │
                               └──────────────┬──────────────┘
                                              │
                                ┌─────────────▼────────────┐
                                │     data/db_config.py    │
                                │   (Environment Parser)   │
                                └──────┬──────────────┬────┘
                                       │              │
                   (If DB_TYPE=sqlite) │              │ (If DB_TYPE=postgres)
                                       ▼              ▼
                     ┌──────────────────┐            ┌──────────────────┐
                     │ Local SQLite DB  │            │  PostgreSQL DB   │
                     │  (Dev & Tests)   │            │   (Production)   │
                     └──────────────────┘            └──────────────────┘
```

- **Local Development / Testing:** Default SQLite database (`data/drought_sahayak.db`) requires zero external setup.
- **Production Deployment:** Managed PostgreSQL (e.g., Supabase, Neon, Render, Railway, AWS RDS) for high concurrency, durability, and seamless scaling.

---

## 2. 🔐 Environment Variables Configuration

Create a `.env` file (or configure environment variables in your cloud dashboard):

```ini
# --- Google Gemini API (For RAG AI Assistant & Multimodal OCR) ---
GEMINI_API_KEY=your_actual_gemini_api_key_here

# --- Database Selection ---
DB_TYPE=postgres

# --- PostgreSQL Connection String (Option A - Recommended) ---
DATABASE_URL=postgresql://postgres:your_password@db_host.supabase.co:5432/postgres

# --- Or Individual PostgreSQL Parameters (Option B) ---
# DB_HOST=localhost
# DB_PORT=5432
# DB_NAME=drought_sahayak
# DB_USER=postgres
# DB_PASSWORD=your_password
```

> ⚠️ **IMPORTANT SECURITY RULE:** Never commit your `.env` file or real API keys to GitHub. Add `.env` to `.gitignore`.

---

## 3. ☁️ Deployment Option A: Streamlit Community Cloud + Cloud PostgreSQL (Free)

### Step 1: Set Up Free Cloud PostgreSQL
1. Create a free PostgreSQL database on [Supabase](https://supabase.com) or [Neon](https://neon.tech).
2. Copy the PostgreSQL connection URI (`DATABASE_URL`).

### Step 2: Migrate Seed Data to Cloud Database
From your local terminal, run the safe migration utility:
```bash
DATABASE_URL="your_cloud_postgres_uri" python data/migrate_sqlite_to_postgres.py
```

### Step 3: Deploy to Streamlit Cloud
1. Push your code to GitHub (ensure `.env` is NOT committed).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and create a **New App**.
3. Select your repository, branch `main`, and main file `app.py`.
4. Under **Advanced Settings ➡️ Secrets**, add:
   ```toml
   GEMINI_API_KEY = "your_actual_gemini_api_key"
   DB_TYPE = "postgres"
   DATABASE_URL = "your_cloud_postgres_uri"
   ```
5. Click **Deploy!**

---

## 4. 🐳 Deployment Option B: Docker & Docker Compose (One-Click Stack)

To run the complete production stack (Streamlit App + PostgreSQL 16) locally or on a VPS:

### Step 1: Start Container Stack
```bash
docker-compose up -d --build
```

### Step 2: Check Logs and Status
```bash
docker-compose ps
docker-compose logs -f app
```

### Step 3: Access Application
Open **`http://localhost:8501`** in your browser.

### Step 4: Stop Containers
```bash
docker-compose down
```

---

## 5. 🚆 Deployment Option C: Render / Railway PaaS

### Deploying on Render:
1. Create a **New Web Service** connected to your GitHub repository.
2. Select **Environment:** `Python 3`.
3. Set **Build Command:** `pip install -r requirements.txt`.
4. Set **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`.
5. Add Environment Variables:
   - `GEMINI_API_KEY`: your key.
   - `DB_TYPE`: `postgres` (link Render PostgreSQL instance).
   - `DATABASE_URL`: `Internal Database URL` provided by Render PostgreSQL.

---

## 6. 🔄 Data Migration: SQLite to PostgreSQL

The built-in script [data/migrate_sqlite_to_postgres.py](file:///c:/Users/DELL/Drought%20Sahayak/data/migrate_sqlite_to_postgres.py) provides safe, idempotent migration:

```bash
# Set your target database in .env or via CLI:
DATABASE_URL="postgresql://user:pass@host:5432/dbname" python data/migrate_sqlite_to_postgres.py
```

**Guarantees:**
- Non-destructive: Leaves local SQLite file untouched.
- Preserves all 8 verified schemes, eligibility rules, and document checklists.
- Uses `ON CONFLICT` to allow re-running without generating duplicates.

---

## 7. 🛡️ Security & Ethical Data Policy

1. **Secrets Protection:** All sensitive credentials are read strictly from environment variables.
2. **Zero File Retention:** Farmers' uploaded document images for AI OCR inspection are processed strictly in RAM and are immediately discarded.
3. **Transparent Guidance:** Non-guarantee disclaimer is always displayed on every match card.
