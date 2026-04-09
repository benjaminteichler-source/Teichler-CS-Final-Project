import pytest
from app import app

def test_app_creation():
    """Test that the Flask app is created successfully."""
    assert app is not None
    assert app.name == 'app'

def test_stats_route():
    """Test the /stats route returns JSON."""
    with app.test_client() as client:
        response = client.get('/stats')
        assert response.status_code == 200
        assert response.is_json