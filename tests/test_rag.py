import pytest
from unittest.mock import patch, MagicMock
from utils.rag_engine import retrieve_context, generate_answer

def test_retrieve_context_no_db(monkeypatch):
    """Test retrieval when ChromaDB is not yet built or available."""
    # Mock get_chroma_path to point to a non-existent directory
    monkeypatch.setattr("utils.rag_engine.os.path.exists", lambda path: False)
    docs, metas = retrieve_context("What is PMFBY?")
    assert docs == []
    assert metas == []

@patch("utils.rag_engine.retrieve_context")
def test_generate_answer_empty_context(mock_retrieve):
    """Test behavior when no relevant documents are found in DB."""
    mock_retrieve.return_value = ([], [])
    
    answer, sources = generate_answer("What is PMFBY?")
    assert "could not find any verified official scheme information" in answer
    assert sources == []

@patch("utils.rag_engine.retrieve_context")
@patch("utils.rag_engine.os.environ.get")
def test_generate_answer_fallback_no_api_key(mock_env_get, mock_retrieve):
    """Test fallback behavior when GEMINI_API_KEY is not set."""
    # Mock missing API key
    mock_env_get.return_value = None
    
    # Mock retrieved context
    mock_retrieve.return_value = (
        ["Scheme Name: PMFBY\nPurpose: Crop Insurance"], 
        [{"name": "PMFBY", "url": "https://pmfby.gov.in"}]
    )
    
    answer, sources = generate_answer("What is PMFBY?")
    
    # Should contain fallback warning and raw text
    assert "AI generation unavailable" in answer
    assert "Scheme Name: PMFBY" in answer
    assert len(sources) == 1
    assert sources[0] == ("PMFBY", "https://pmfby.gov.in")

@patch("utils.rag_engine.retrieve_context")
@patch("utils.rag_engine.os.environ.get")
@patch("utils.rag_engine.genai.Client")
def test_generate_answer_api_success(mock_client_class, mock_env_get, mock_retrieve):
    """Test successful generation using the Gemini API."""
    mock_env_get.return_value = "fake_key"
    
    mock_retrieve.return_value = (
        ["Scheme Name: PMFBY\nPurpose: Crop Insurance"], 
        [{"name": "PMFBY", "url": "https://pmfby.gov.in"}]
    )
    
    # Setup mock API response
    mock_client_instance = MagicMock()
    mock_models = MagicMock()
    mock_response = MagicMock()
    mock_response.text = "PMFBY is a crop insurance scheme."
    mock_models.generate_content.return_value = mock_response
    mock_client_instance.models = mock_models
    mock_client_class.return_value = mock_client_instance
    
    answer, sources = generate_answer("Tell me about PMFBY")
    
    assert answer == "PMFBY is a crop insurance scheme."
    assert len(sources) == 1
    assert sources[0] == ("PMFBY", "https://pmfby.gov.in")


def test_retrieve_context_loan_waiver_retrieves_verified_scheme():
    """Verify that 'I need loan waiver' retrieves the official verified restructuring scheme."""
    docs, metas = retrieve_context("I need loan waiver", k=2)
    assert len(docs) > 0
    top_scheme_name = metas[0].get("scheme_name")
    assert "Maharashtra State Drought Crop Loan Restructuring & Recovery Moratorium" in top_scheme_name
    assert metas[0].get("verified") is True


def test_indexer_idempotence():
    """Verify that running index_schemes repeatedly does not create duplicate vectors."""
    from utils.indexer import index_schemes
    import chromadb
    from utils.rag_engine import get_chroma_path

    # First run
    count1 = index_schemes(verified_only=True)
    client = chromadb.PersistentClient(path=str(get_chroma_path()))
    col = client.get_collection("schemes")
    initial_count = col.count()

    # Second run
    count2 = index_schemes(verified_only=True)
    subsequent_count = col.count()

    assert count1 == count2
    assert initial_count == subsequent_count


@patch("utils.rag_engine.retrieve_context")
@patch("utils.rag_engine.os.environ.get")
@patch("utils.rag_engine.genai.Client")
def test_generate_answer_api_error_fallback(mock_client_class, mock_env_get, mock_retrieve):
    """Test that API exceptions fallback to raw verified context without crashing."""
    mock_env_get.return_value = "invalid_or_expired_key"
    mock_retrieve.return_value = (
        ["Scheme Name: PMFBY\nPurpose: Crop Insurance"],
        [{"name": "PMFBY", "url": "https://pmfby.gov.in"}]
    )

    mock_client_instance = MagicMock()
    mock_client_instance.models.generate_content.side_effect = Exception("API_KEY_INVALID: Key not found")
    mock_client_class.return_value = mock_client_instance

    answer, sources = generate_answer("Tell me about PMFBY")
    assert "AI generation failed" in answer
    assert "Scheme Name: PMFBY" in answer
    assert len(sources) == 1


@patch("utils.rag_engine.retrieve_context")
def test_generate_answer_marathi_empty_context(mock_retrieve):
    """Test behavior when no relevant documents are found in DB with Marathi language."""
    mock_retrieve.return_value = ([], [])
    answer, sources = generate_answer("पीक विमा माहिती", lang="mr")
    assert "डेटाबेसमध्ये आपल्या प्रश्नाशी जुळणारी" in answer
    assert sources == []


@patch("utils.rag_engine.retrieve_context")
@patch("utils.rag_engine.os.environ.get")
def test_generate_answer_marathi_fallback_no_api_key(mock_env_get, mock_retrieve):
    """Test Marathi fallback behavior when GEMINI_API_KEY is not set."""
    mock_env_get.return_value = None
    mock_retrieve.return_value = (
        ["Scheme Name: PMFBY\nPurpose: Crop Insurance"],
        [{"name": "PMFBY", "url": "https://pmfby.gov.in"}]
    )
    answer, sources = generate_answer("पीक विमा", lang="mr")
    assert "एआय विश्लेषण अनुपलब्ध" in answer
    assert "Scheme Name: PMFBY" in answer
    assert len(sources) == 1

