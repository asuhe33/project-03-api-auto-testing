"""POST, PUT, DELETE endpoint tests for JSONPlaceholder API."""
import pytest
import requests


class TestCreatePost:
    """Tests for POST /posts."""

    def test_create_valid_post(self, api, base_url):
        """POST a valid post should return 201."""
        payload = {"title": "Test Post", "body": "Test body", "userId": 1}
        resp = api.post(f"{base_url}/posts", json=payload)
        assert resp.status_code == 201, f"Expected 201, got {resp.status_code}"
        data = resp.json()
        assert data["title"] == payload["title"]
        assert "id" in data


class TestUpdatePost:
    """Tests for PUT /posts/{id}."""

    def test_update_post(self, api, base_url):
        """PUT update a post should return updated data."""
        payload = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
        resp = api.put(f"{base_url}/posts/1", json=payload)
        assert resp.status_code == 200
        assert resp.json()["title"] == "Updated"


class TestDeletePost:
    """Tests for DELETE /posts/{id}."""

    def test_delete_post(self, api, base_url):
        """DELETE a post should return 200."""
        resp = api.delete(f"{base_url}/posts/1")
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"

    def test_delete_nonexistent_post(self, api, base_url):
        """DELETE non-existent post returns 200 (JSONPlaceholder mock)."""
        resp = api.delete(f"{base_url}/posts/99999")
        # JSONPlaceholder always returns 200 for DELETE
        assert resp.status_code in (200, 404)
