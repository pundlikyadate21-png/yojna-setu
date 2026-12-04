import os
import logging
from pathlib import Path
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

try:
    import chromadb
except ImportError:
    logger.error("ChromaDB library is not installed in the active environment.")
    chromadb = None

try:
    import groq
except ImportError:
    logger.warning("groq library is not installed in the active environment.")
    groq = None

try:
    from google import genai
except ImportError:
    logger.warning("google-genai library is not installed in the active environment.")
    genai = None

# Load environment variables (.env) securely
load_dotenv()


def get_chroma_path() -> Path:
    return Path(__file__).parent.parent / "data" / "chroma_db"


def get_sqlite_path() -> Path:
    return Path(__file__).parent.parent / "data" / "yojna_setu.db"


def retrieve_context(query: str, k: int = 3):
    """
    Retrieves top-k relevant verified scheme records from ChromaDB.
    
    If the database or collection is missing or empty, automatically initiates
    ingestion of verified scheme records.
    """
    if chromadb is None:
        logger.error("ChromaDB is not installed.")
        raise RuntimeError("ChromaDB is not installed.")

    chroma_path = get_chroma_path()
    sqlite_path = get_sqlite_path()

    # If Chroma directory doesn't exist, try initial ingestion if DB exists
    if not os.path.exists(chroma_path):
        if os.path.exists(sqlite_path):
            try:
                from utils.indexer import index_schemes
                logger.info("ChromaDB directory missing. Running initial indexing of verified schemes.")
                index_schemes(verified_only=True)
            except Exception as e:
                logger.warning("Automatic indexing could not run: %s", e)
                return [], []
        else:
            return [], []

    if not os.path.exists(chroma_path):
        return [], []

    try:
        client = chromadb.PersistentClient(path=str(chroma_path))
        
        # Check or create collection
        try:
            collection = client.get_collection("schemes")
        except Exception:
            # Collection missing: index schemes
            from utils.indexer import index_schemes
            logger.info("Collection 'schemes' missing. Ingesting verified schemes.")
            index_schemes(verified_only=True)
            collection = client.get_collection("schemes")

        # If collection exists but is empty, trigger ingestion
        if collection.count() == 0:
            from utils.indexer import index_schemes
            logger.info("ChromaDB collection is empty. Ingesting verified schemes.")
            index_schemes(verified_only=True)

        results = collection.query(
            query_texts=[query],
            n_results=k
        )

        if not results['documents'] or not results['documents'][0]:
            logger.info("No matching records found in ChromaDB for query: '%s'", query)
            return [], []

        logger.info("Retrieved %d context chunks for query: '%s'", len(results['documents'][0]), query)
        return results['documents'][0], results['metadatas'][0]

    except Exception as e:
        logger.error("ChromaDB retrieval error: %s", e)
        return [], []


def generate_answer(query: str, lang: str = "en"):
    """
    Generates a grounded answer using Groq based strictly on retrieved scheme context.
    Supports both English and Marathi outputs based on `lang` parameter ('en' or 'mr').
    Falls back gracefully if the API fails or is not configured.
    """
    try:
        documents, metadatas = retrieve_context(query)
    except Exception as e:
        logger.error("Context retrieval failed: %s", e)
        err_prefix = "माहिती मिळवण्यात त्रुटी:" if lang == "mr" else "Error retrieving context:"
        return f"{err_prefix} {str(e)}", []

    if not documents:
        if lang == "mr":
            return (
                "डेटाबेसमध्ये आपल्या प्रश्नाशी जुळणारी पडताळणी केलेली अधिकृत योजना माहिती आढळली नाही. "
                "कृपया इंडेक्सर चालवला असल्याची खात्री करा.",
                []
            )
        return (
            "I could not find any verified official scheme information matching your query in the database. "
            "Please ensure you have run the indexer.",
            []
        )

    # Construct context string from retrieved chunks
    context_text = "\n\n".join(documents)

    # Extract unique source names and URLs for verified citations
    unique_sources = []
    seen = set()
    for m in metadatas:
        if m:
            s_name = m.get('scheme_name') or m.get('name') or 'Unknown Scheme'
            s_url = m.get('official_url') or m.get('url') or '#'
            if s_name not in seen:
                unique_sources.append((s_name, s_url))
                seen.add(s_name)

    # Retrieve Groq API key exclusively
    groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not groq_api_key:
        raise RuntimeError("GROQ_API_KEY not set in environment.")
    active_key = groq_api_key
    use_groq = True  # Force use of Groq provider

    if not active_key or (use_groq and groq is None) or (not use_groq and genai is None):
        logger.info("LLM API key missing or provider library not installed. Providing raw verified context fallback.")
        if lang == "mr":
            fallback_msg = (
                "?? AI ?????? ?????? ???? (API Key ??? ???? ????? ???????? ??????? ????). "
                "???? ?????? ?????????? ????????? ?????? ???? ???:\n\n"
            )
        else:
            fallback_msg = (
                "?? AI generation unavailable (API key missing or library not installed). "
                "Here is the raw verified information:\n\n"
            )
        fallback_msg += context_text
        return fallback_msg, unique_sources

    # Strict grounded prompt preserving ethical principles & loan waiver policy
    lang_instruction = (
        "Respond completely and fluently in Marathi (?????) using clear, respectful, and accessible terminology for farmers. "
        "Keep official scheme names (like PMFBY, SDRF, PoCRA), GR numbers, and portal URLs verbatim."
        if lang == "mr"
        else "Respond clearly, respectfully, and concisely in English."
    )

    prompt = f"""
You are Yojna Setu AI, an expert agricultural assistance agent for drought-affected farmers in Maharashtra.
Your sole mission is to provide accurate, grounded assistance using ONLY the provided verified official context below.

LANGUAGE REQUIREMENT:
{lang_instruction}

CRITICAL RULES:
1. ONLY use the verified context provided below. NEVER invent or assume eligibility criteria, benefits, deadlines, or relief amounts.
2. If asked about a "loan waiver", "karj mafi", or debt relief:
   - Identify the official verified drought scheme: "Maharashtra State Drought Crop Loan Restructuring & Recovery Moratorium".
   - Explain clearly that an unconditional blanket loan waiver is NOT an active verified drought relief scheme in current records.
   - Explain ONLY the applicable verified relief: short-term crop loan conversion into medium-term loans (3-5 years) with a 1-year moratorium and stay on coercive recovery in officially declared drought talukas.
   - List only its official eligibility conditions and required documents from the context.
3. If the retrieved evidence does not establish an answer, state clearly: "I do not have verified information on this from official government records." (Translate to Marathi if answering in Marathi).
4. Do NOT mix unrelated schemes or present confusing alternatives when one relevant scheme is supported by the evidence.
5. Clearly distinguish verified facts from procedures that require official confirmation by local authorities (e.g. Talathi, Tehsil, or bank branch).
6. Keep the language simple, respectful, and beginner-friendly for farmers.

Verified Official Context:
{context_text}

Farmer Query:
{query}
"""

    provider_name = "Groq" if use_groq else "Groq"
    try:
        if use_groq:
            client = groq.Groq(api_key=active_key)
            model_name = os.environ.get("GROQ_MODEL", "qwen/qwen3.8-27b")
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are Yojna Setu AI, an expert agricultural assistance agent for drought-affected farmers in Maharashtra."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
                max_tokens=1500
            )
            return response.choices[0].message.content, unique_sources
        else:
            client = genai.Client(api_key=active_key)
            response = client.models.generate_content(
                model=os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile"),
                contents=prompt,
            )
            return response.text, unique_sources

    except Exception as e:
        err_msg = str(e)
        logger.error("%s API generation error: %s", provider_name, type(e).__name__)
        
        # Categorize user-facing message based on root cause
        if "API_KEY_INVALID" in err_msg or "invalid" in err_msg.lower() and "key" in err_msg.lower() or "401" in err_msg:
            reason = f"The configured {provider_name} API Key is invalid or unauthorized." if lang != "mr" else f"???????? ?????? {provider_name} API Key ???? ????? ??????? ???."
        elif "quota" in err_msg.lower() or "429" in err_msg or "rate limit" in err_msg.lower():
            reason = f"{provider_name} API quota exceeded or rate limit reached." if lang != "mr" else f"{provider_name} API ???? ????? ????? ??? ????? ????? ???."
        elif "timeout" in err_msg.lower() or "deadline" in err_msg.lower():
            reason = "API request timed out." if lang != "mr" else "API ?????? ??? ????? (Timeout)."
        else:
            reason = f"API error ({type(e).__name__})" if lang != "mr" else f"API ?????? ({type(e).__name__})"

        if lang == "mr":
            fallback_msg = f"?? AI ?????? ??????? ???? ({reason}). ???? ?????? ?????????? ????????? ?????? ???? ???:\n\n"
        else:
            fallback_msg = f"?? AI generation failed ({reason}). Here is the raw verified information:\n\n"
        fallback_msg += context_text
        return fallback_msg, unique_sources
