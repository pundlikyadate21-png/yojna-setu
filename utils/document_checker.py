"""
document_checker.py — Document Readiness and Multimodal AI Document Inspector.

Features:
  1. Standard farmer document repository & scheme document retrieval.
  2. In-memory multimodal OCR inspection using Gemini 2.5 Flash Vision.
  3. Strict zero-retention privacy policy and non-authenticity disclaimer.
  4. File size and format validation with safe in-memory processing.
"""

import os
import io
import base64
import logging
from typing import List, Dict, Any, Optional, Tuple
from dotenv import load_dotenv
from PIL import Image

from data.database import init_db, fetch_all_schemes_with_details

logger = logging.getLogger(__name__)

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

load_dotenv()

# Maximum allowed file size for document inspection (5MB)
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024
ALLOWED_IMAGE_FORMATS = {"JPEG", "JPG", "PNG", "WEBP"}
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

# Standard essential documents commonly required across agricultural relief schemes in Maharashtra
COMMON_FARMER_DOCUMENTS = [
    "7/12 & 8-A Land Record Extract",
    "Aadhaar Card",
    "Bank Passbook / Cancelled Cheque",
    "Crop Sowing Certificate (Pik Pahani / e-Pik Pahani)",
    "Talathi Panchnama (Crop Damage Assessment Report)",
    "Kisan Credit Card (KCC) Statement / Debit Receipt",
    "Caste / Category Certificate (if applying for targeted subsidies)",
]


def get_documents_for_scheme(
    scheme_name: str, db_path: Optional[str] = None
) -> List[Dict[str, Any]]:
    """
    Retrieves the document checklist for a specific scheme from the database.
    """
    conn = init_db(db_path=db_path)
    all_schemes = fetch_all_schemes_with_details(conn)
    conn.close()

    for s in all_schemes:
        if s["scheme_name"].strip().lower() == scheme_name.strip().lower() or scheme_name.lower() in s["scheme_name"].lower():
            return s.get("documents", [])
    return []


def analyze_document_with_ai(image_file, expected_doc_type: str) -> Tuple[bool, str]:
    """
    Takes an image file buffer and inspects it in-memory using Gemini Vision
    to verify if the visual layout and text superficially match expected_doc_type.
    
    Safety, Security & Privacy:
      - Validates file size (<= 5MB) and image types (JPG, PNG, WEBP).
      - Images are analyzed strictly in-memory (RAM buffer); never saved to disk.
      - Zero retention of personal data or images; never logs personal identity numbers.
      - Never claims legal authenticity or official government validity.
      - Does not claim document is inspected when AI generation fails.

    Returns:
        (bool, str): (True if superficial match, False if not/failed, along with explanation).
    """
    if not image_file:
        return False, "No file provided for inspection."

    # Retrieve Groq API key exclusively
    groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not groq_api_key:
        raise RuntimeError("GROQ_API_KEY not set in environment.")
    active_key = groq_api_key
    use_groq = True  # Force Groq provider

    if not active_key or (use_groq and groq is None) or (not use_groq and genai is None):
        return False, "AI generation unavailable. API key missing or library not installed."

    # Validate file size if file object exposes size
    if hasattr(image_file, "size") and image_file.size > MAX_FILE_SIZE_BYTES:
        return False, f"File exceeds maximum allowed size of 5MB ({image_file.size / (1024*1024):.1f}MB uploaded)."

    # Validate file extension if file object exposes name
    if hasattr(image_file, "name"):
        ext = os.path.splitext(image_file.name)[1].lower()
        if ext and ext not in ALLOWED_EXTENSIONS:
            return False, f"Unsupported file extension '{ext}'. Allowed formats: JPG, JPEG, PNG, WEBP."

    try:
        # Load and validate the image in-memory using PIL
        img = Image.open(image_file)
        
        # Validate format if format is detected as string
        img_format = getattr(img, "format", None)
        if isinstance(img_format, str) and img_format.upper() not in ALLOWED_IMAGE_FORMATS:
            return False, f"Unsupported image format '{img_format}'. Allowed formats: JPG, PNG, WEBP."

        # Convert to RGB if necessary (e.g. RGBA pngs)
        if img.mode != 'RGB':
            img = img.convert('RGB')

    except Exception as e:
        logger.warning("Invalid image file uploaded: %s", type(e).__name__)
        return False, f"Invalid or unreadable image file: {str(e)}"

    provider_name = "Groq" if use_groq else "Gemini"
    try:
        prompt = f"""
Analyze the provided document image. Does it appear to be a '{expected_doc_type}'? 
Answer YES or NO, followed by a very brief (1-2 sentence) reason. 
CRITICAL PRIVACY & SAFETY RULES:
- You are NOT verifying its authenticity, legality, or official government validity. 
- You are ONLY checking if the visual layout and text headings superficially match the expected document type.
- Do NOT transcribe, extract, or repeat any Aadhaar numbers, personal phone numbers, or private identities.
"""
        if use_groq:
            # Convert in-memory PIL image to base64 JPEG
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=85)
            b64_img = base64.b64encode(buf.getvalue()).decode("utf-8")

            client = groq.Groq(api_key=active_key)
            model_name = os.environ.get("GROQ_VISION_MODEL", "qwen/qwen3.8-27b")
            response = client.chat.completions.create(
                model=model_name,
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64_img}"}}
                    ]
                }],
                temperature=0.1,
                max_tokens=300
            )
            result_text = response.choices[0].message.content.strip()
        else:
            client = genai.Client(api_key=active_key)
            response = client.models.generate_content(
                model=os.environ.get("GEMINI_MODEL", "gemini-3.8-flash"),
                contents=[prompt, img]
            )
            result_text = response.text.strip()
        
        is_match = result_text.upper().startswith("YES")
        return is_match, result_text
        
    except Exception as e:
        err_msg = str(e)
        logger.error("AI document inspection call failed (%s): %s", provider_name, type(e).__name__)
        
        if "API_KEY_INVALID" in err_msg or "invalid" in err_msg.lower() and "key" in err_msg.lower() or "401" in err_msg:
            reason = f"The configured {provider_name} API Key is invalid or unauthorized."
        elif "quota" in err_msg.lower() or "429" in err_msg or "rate limit" in err_msg.lower():
            reason = "API quota exceeded or rate limit reached. Please try again later."
        elif "timeout" in err_msg.lower() or "deadline" in err_msg.lower():
            reason = "Request timed out."
        else:
            reason = f"API error ({type(e).__name__})"

        return False, f"AI inspection failed: {reason}. Document could not be analyzed."
