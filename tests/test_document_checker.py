import pytest
from unittest.mock import patch, MagicMock
from utils.document_checker import analyze_document_with_ai

@patch("utils.document_checker.os.environ.get")
def test_analyze_document_no_api_key(mock_env_get):
    """Test fallback when no API key is provided."""
    mock_env_get.return_value = None
    
    # We pass a dummy string instead of a real file for this test
    # since it should fail before opening the file.
    is_match, reason = analyze_document_with_ai("dummy_file.jpg", "Aadhaar Card")
    
    assert is_match is False
    assert "AI generation unavailable" in reason

@patch("utils.document_checker.Image.open")
@patch("utils.document_checker.os.environ.get")
@patch("utils.document_checker.genai.Client")
def test_analyze_document_success_match(mock_client_class, mock_env_get, mock_image_open):
    """Test when Gemini correctly identifies the document as a match."""
    mock_env_get.return_value = "fake_key"
    
    # Mock PIL Image
    mock_img = MagicMock()
    mock_img.mode = 'RGB'
    mock_image_open.return_value = mock_img
    
    # Setup mock API response for a YES
    mock_client_instance = MagicMock()
    mock_models = MagicMock()
    mock_response = MagicMock()
    mock_response.text = "YES. The document clearly states '7/12 Extract' at the top."
    mock_models.generate_content.return_value = mock_response
    mock_client_instance.models = mock_models
    mock_client_class.return_value = mock_client_instance
    
    is_match, reason = analyze_document_with_ai("dummy_file.jpg", "7/12 Extract")
    
    assert is_match is True
    assert "YES." in reason

@patch("utils.document_checker.Image.open")
@patch("utils.document_checker.os.environ.get")
@patch("utils.document_checker.genai.Client")
def test_analyze_document_success_no_match(mock_client_class, mock_env_get, mock_image_open):
    """Test when Gemini identifies the document as NOT a match."""
    mock_env_get.return_value = "fake_key"
    
    mock_img = MagicMock()
    mock_img.mode = 'RGB'
    mock_image_open.return_value = mock_img
    
    # Setup mock API response for a NO
    mock_client_instance = MagicMock()
    mock_models = MagicMock()
    mock_response = MagicMock()
    mock_response.text = "NO. This appears to be a grocery receipt."
    mock_models.generate_content.return_value = mock_response
    mock_client_instance.models = mock_models
    mock_client_class.return_value = mock_client_instance
    
    is_match, reason = analyze_document_with_ai("dummy_file.jpg", "Aadhaar Card")
    
    assert is_match is False
    assert "NO." in reason


@patch("utils.document_checker.os.environ.get")
def test_analyze_document_unsupported_file_extension(mock_env_get):
    """Test validation rejection when an unsupported file type is uploaded."""
    mock_env_get.return_value = "fake_key"

    fake_file = MagicMock()
    fake_file.name = "document.pdf"
    fake_file.size = 1024

    is_match, reason = analyze_document_with_ai(fake_file, "Aadhaar Card")
    assert is_match is False
    assert "Unsupported file extension" in reason


@patch("utils.document_checker.os.environ.get")
def test_analyze_document_oversized_file(mock_env_get):
    """Test rejection when file exceeds the 5MB size limit."""
    mock_env_get.return_value = "fake_key"

    fake_file = MagicMock()
    fake_file.name = "huge_photo.jpg"
    fake_file.size = 6 * 1024 * 1024  # 6 MB

    is_match, reason = analyze_document_with_ai(fake_file, "7/12 Extract")
    assert is_match is False
    assert "exceeds maximum allowed size" in reason


@patch("utils.document_checker.Image.open")
@patch("utils.document_checker.os.environ.get")
@patch("utils.document_checker.genai.Client")
def test_analyze_document_api_failure(mock_client_class, mock_env_get, mock_image_open):
    """Test graceful handling when vision API fails (e.g. invalid key or network timeout)."""
    mock_env_get.return_value = "fake_key"

    mock_img = MagicMock()
    mock_img.mode = 'RGB'
    mock_image_open.return_value = mock_img

    mock_client_instance = MagicMock()
    mock_client_instance.models.generate_content.side_effect = Exception("API_KEY_INVALID: Key is revoked")
    mock_client_class.return_value = mock_client_instance

    is_match, reason = analyze_document_with_ai("test.jpg", "Aadhaar Card")
    assert is_match is False
    assert "AI inspection failed" in reason
    assert "could not be analyzed" in reason
