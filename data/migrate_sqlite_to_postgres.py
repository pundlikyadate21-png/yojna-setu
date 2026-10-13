"""
migrate_sqlite_to_postgres.py — Non-destructive SQLite to PostgreSQL Data Migration Tool.

This script safely transfers all verified scheme records, eligibility conditions,
and document checklists from the local SQLite database to a production PostgreSQL database.

Safety Guarantees:
  1. Non-destructive: Does NOT alter, truncate, or delete the source SQLite database.
  2. Idempotent: Uses ON CONFLICT upsert on PostgreSQL to prevent duplicates.
  3. Relational integrity: Preserves foreign key relationships across schemes, conditions, and documents.

Usage:
  # 1. Configure DATABASE_URL in your .env or environment:
  #    DATABASE_URL=postgresql://user:password@localhost:5432/drought_sahayak
  # 2. Run migration:
  #    python data/migrate_sqlite_to_postgres.py
"""

import sys
import os
from typing import Dict, Any, Optional

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.database import (
    get_connection,
    create_tables,
    seed_database,
    fetch_all_schemes_with_details,
    get_default_db_path,
    get_default_seed_path,
    is_postgres_connection,
    PSYCOPG2_AVAILABLE,
)
from data.db_config import (
    get_db_config,
    is_postgres_configured,
    get_postgres_connection_params,
)


def migrate_to_postgres(
    sqlite_db_path: Optional[str] = None,
    pg_dsn: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Executes a safe migration from SQLite (or seed JSON) to PostgreSQL.
    Returns a summary dictionary with counts.
    """
    if not PSYCOPG2_AVAILABLE:
        return {
            "success": False,
            "error": "psycopg2 is not installed. Install with 'pip install psycopg2-binary'.",
        }

    import psycopg2
    import psycopg2.extras

    # 1. Connect to PostgreSQL
    try:
        if pg_dsn:
            pg_conn = psycopg2.connect(pg_dsn, cursor_factory=psycopg2.extras.DictCursor)
        else:
            params = get_postgres_connection_params()
            pg_conn = psycopg2.connect(**params, cursor_factory=psycopg2.extras.DictCursor)
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to connect to PostgreSQL: {e}",
        }

    try:
        # 2. Create PostgreSQL tables if not exist
        create_tables(pg_conn)

        # 3. Read schemes from SQLite
        if sqlite_db_path is None:
            sqlite_db_path = get_default_db_path()

        if os.path.exists(sqlite_db_path):
            sqlite_conn = get_connection(db_path=sqlite_db_path, force_sqlite=True)
            schemes_to_migrate = fetch_all_schemes_with_details(sqlite_conn)
            sqlite_conn.close()
        else:
            schemes_to_migrate = []

        # If SQLite has no schemes, seed directly into PostgreSQL from JSON
        if not schemes_to_migrate:
            print("ℹ️ Source SQLite database empty/missing. Seeding PostgreSQL from master JSON...")
            seed_count = seed_database(pg_conn, seed_path=get_default_seed_path())
            pg_conn.close()
            return {
                "success": True,
                "schemes_migrated": seed_count,
                "source": "seed_schemes.json",
            }

        # 4. Insert records into PostgreSQL with relational integrity
        cursor = pg_conn.cursor()
        migrated_schemes = 0
        migrated_conditions = 0
        migrated_documents = 0

        for scheme in schemes_to_migrate:
            cursor.execute(
                """
                INSERT INTO schemes (
                    scheme_name, purpose, launched_by, assistance_type,
                    eligible_districts, eligible_crops, insurance_required,
                    official_url, data_verified, last_verified_date,
                    verification_source
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (scheme_name) DO UPDATE SET
                    purpose = EXCLUDED.purpose,
                    launched_by = EXCLUDED.launched_by,
                    assistance_type = EXCLUDED.assistance_type,
                    eligible_districts = EXCLUDED.eligible_districts,
                    eligible_crops = EXCLUDED.eligible_crops,
                    insurance_required = EXCLUDED.insurance_required,
                    official_url = EXCLUDED.official_url,
                    data_verified = EXCLUDED.data_verified,
                    last_verified_date = EXCLUDED.last_verified_date,
                    verification_source = EXCLUDED.verification_source
                RETURNING scheme_id;
                """,
                (
                    scheme["scheme_name"],
                    scheme["purpose"],
                    scheme["launched_by"],
                    scheme["assistance_type"],
                    scheme["eligible_districts"],
                    scheme["eligible_crops"],
                    1 if scheme.get("insurance_required") else 0,
                    scheme["official_url"],
                    1 if scheme.get("data_verified") else 0,
                    scheme.get("last_verified_date"),
                    scheme.get("verification_source", ""),
                ),
            )
            scheme_id = cursor.fetchone()[0]
            migrated_schemes += 1

            # Clean and re-insert child conditions
            cursor.execute("DELETE FROM eligibility_conditions WHERE scheme_id = %s;", (scheme_id,))
            for cond in scheme.get("eligibility_conditions", []):
                cursor.execute(
                    """
                    INSERT INTO eligibility_conditions (
                        scheme_id, category, condition_text, is_mandatory
                    ) VALUES (%s, %s, %s, %s);
                    """,
                    (
                        scheme_id,
                        cond["category"],
                        cond["condition_text"],
                        1 if cond.get("is_mandatory", True) else 0,
                    ),
                )
                migrated_conditions += 1

            # Clean and re-insert child documents
            cursor.execute("DELETE FROM documents WHERE scheme_id = %s;", (scheme_id,))
            for doc in scheme.get("documents", []):
                cursor.execute(
                    """
                    INSERT INTO documents (
                        scheme_id, document_name, description, is_mandatory
                    ) VALUES (%s, %s, %s, %s);
                    """,
                    (
                        scheme_id,
                        doc["document_name"],
                        doc.get("description", ""),
                        1 if doc.get("is_mandatory", True) else 0,
                    ),
                )
                migrated_documents += 1

        pg_conn.commit()
        pg_conn.close()

        return {
            "success": True,
            "schemes_migrated": migrated_schemes,
            "conditions_migrated": migrated_conditions,
            "documents_migrated": migrated_documents,
            "source": sqlite_db_path,
        }

    except Exception as e:
        pg_conn.rollback()
        pg_conn.close()
        return {
            "success": False,
            "error": f"Migration transaction failed: {e}",
        }


if __name__ == "__main__":
    print("🌾 DroughtSahayak AI — Database Migration to PostgreSQL")
    print("---------------------------------------------------------")
    config = get_db_config()
    print(f"Target DB Type: {config['db_type']}")
    print(f"Target Host   : {config['pg_host']}:{config['pg_port']}/{config['pg_name']}")

    result = migrate_to_postgres()
    if result["success"]:
        print(f"\n✅ Migration completed successfully!")
        print(f"   - Schemes migrated   : {result.get('schemes_migrated', 0)}")
        print(f"   - Conditions migrated: {result.get('conditions_migrated', 0)}")
        print(f"   - Documents migrated : {result.get('documents_migrated', 0)}")
    else:
        print(f"\n❌ Migration failed: {result.get('error')}")
        sys.exit(1)
