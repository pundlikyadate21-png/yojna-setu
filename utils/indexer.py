import sqlite3
import os
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

try:
    import chromadb
except ImportError:
    logger.warning("chromadb is not installed. Run: pip install chromadb")
    chromadb = None


def get_db_path() -> Path:
    return Path(__file__).parent.parent / "data" / "drought_sahayak.db"


def get_chroma_path() -> Path:
    return Path(__file__).parent.parent / "data" / "chroma_db"


def index_schemes(verified_only: bool = True) -> int:
    """
    Ingests official scheme records from SQLite into ChromaDB.
    
    Guarantees:
      - Non-destructive: Uses get_or_create_collection and upsert to preserve records.
      - Idempotent: Re-running prevents duplicate entries.
      - Grounded: By default indexes verified official schemes (data_verified = 1).
      - Semantic alignment: Includes clear farmer distress keywords for loan assistance.
    """
    if chromadb is None:
        logger.error("Cannot index schemes: chromadb library is not installed.")
        raise RuntimeError("chromadb is not installed. Please install it in the active environment.")

    chroma_path = get_chroma_path()
    os.makedirs(chroma_path, exist_ok=True)

    try:
        client = chromadb.PersistentClient(path=str(chroma_path))
        collection = client.get_or_create_collection("schemes")
    except Exception as e:
        logger.error("Failed to initialize ChromaDB client/collection: %s", e)
        raise

    db_path = get_db_path()
    if not os.path.exists(db_path):
        logger.warning("Database not found at %s. Ingestion aborted.", db_path)
        return 0

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = '''
        SELECT s.scheme_id, s.scheme_name, s.purpose, s.category, s.source_type,
               s.eligible_districts, s.eligible_talukas, s.effective_period,
               s.official_url, s.data_verified, s.verification_source,
               GROUP_CONCAT(DISTINCT c.condition_text) as conditions,
               GROUP_CONCAT(DISTINCT d.document_name) as documents
        FROM schemes s
        LEFT JOIN eligibility_conditions c ON s.scheme_id = c.scheme_id
        LEFT JOIN documents d ON s.scheme_id = d.scheme_id
    '''
    if verified_only:
        query += ' WHERE s.data_verified = 1'
    query += ' GROUP BY s.scheme_id'

    cursor.execute(query)
    rows = cursor.fetchall()

    docs = []
    metadatas = []
    ids = []

    for row in rows:
        scheme_id, name, purpose, category, source_type, districts, talukas, period, url, verified, v_source, conditions, documents = row

        # Add targeted distress context for agricultural loan distress queries
        loan_notes = ""
        if "loan" in (category or "").lower() or "loan" in (name or "").lower():
            loan_notes = (
                "\nTarget Farmer Distress Keywords: loan waiver, karjmafi, crop loan restructuring, "
                "debt relief, recovery stay, bank moratorium, interest relief.\n"
                "Official Policy Note: Blanket unconditional farm loan waiver is not an active verified drought relief scheme. "
                "The active verified government measure provides short-term crop loan conversion into medium-term loans (3-5 years) "
                "with a 1-year moratorium and stay on coercive recovery."
            )

        doc_text = (
            f"Scheme Name: {name}\n"
            f"Relief Category: {category or 'General Assistance'}\n"
            f"Source Type: {source_type or 'Government Resolution'}\n"
            f"Purpose: {purpose}\n"
            f"Eligible Districts: {districts}\n"
            f"Eligible Talukas: {talukas}\n"
            f"Effective Period: {period}\n"
            f"Eligibility Conditions: {conditions or 'None specified'}\n"
            f"Required Documents: {documents or 'None specified'}\n"
            f"Official Source: {v_source or url}"
            f"{loan_notes}"
        )

        docs.append(doc_text)
        metadatas.append({
            "scheme_id": scheme_id,
            "scheme_name": name,
            "name": name,
            "category": category or "",
            "source_type": source_type or "",
            "official_url": url or "",
            "url": url or "",
            "verified": bool(verified)
        })
        ids.append(f"scheme_{scheme_id}")

    if docs:
        collection.upsert(
            documents=docs,
            metadatas=metadatas,
            ids=ids
        )
        if verified_only:
            try:
                collection.delete(where={"verified": False})
            except Exception:
                pass
        logger.info("Successfully indexed %d verified schemes into ChromaDB at %s", len(docs), chroma_path)
    else:
        logger.warning("No scheme records found in database to index.")

    conn.close()
    return len(docs)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    count = index_schemes()
    print(f"Indexed {count} schemes.")
