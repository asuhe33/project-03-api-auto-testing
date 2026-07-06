"""Pytest fixtures for API testing."""
import pytest
import requests
from config import API_BASE_URL, REQUEST_TIMEOUT


@pytest.fixture(scope="session")
def api():
    """Create an API session that persists across tests."""
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json",
    })
    yield session
    session.close()


@pytest.fixture(scope="session")
def base_url():
    """Return the API base URL."""
    return API_BASE_URL


@pytest.fixture(scope="session")
def timeout():
    """Return request timeout."""
    return REQUEST_TIMEOUT


@pytest.fixture
def ensure_test_post(api, base_url):
    """Ensure a test post exists and return its data."""
    test_post = {
        "title": "Fixture Test Post",
        "body": "Created by pytest fixture for testing purposes.",
        "userId": 1,
    }
    resp = api.post(f"{base_url}/posts", json=test_post)
    assert resp.status_code == 201
    return resp.json()
