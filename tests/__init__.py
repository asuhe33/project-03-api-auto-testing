"""GET endpoint tests for JSONPlaceholder API."""
import pytest
import requests


class TestGetPosts:
    """Tests for GET /posts endpoints."""

    def test_get_all_posts(self, api, base_url):
        """GET /posts should return 100 posts."""
        resp = api.get(f"{base_url}/posts")
        assert resp.status_code == 200
        data = resp.json()
        assert isinstance(data, list)
        assert len(data) == 100, f"Expected 100 posts, got {len(data)}"

    def test_get_post_by_id(self, api, base_url):
        """GET /posts/1 should return the first post."""
        resp = api.get(f"{base_url}/posts/1")
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == 1
        assert "title" in data
        assert "body" in data

    def test_get_post_not_found(self, api, base_url):
        """GET /posts/99999 should return 404."""
        resp = api.get(f"{base_url}/posts/99999")
        assert resp.status_code == 404

    def test_get_posts_pagination(self, api, base_url):
        """GET /posts?_page=1&_limit=5 should return 5 posts."""
        resp = api.get(f"{base_url}/posts", params={"_page": 1, "_limit": 5})
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) <= 5


class TestGetComments:
    """Tests for GET /comments endpoints."""

    def test_comments_for_post(self, api, base_url):
        """GET /posts/1/comments should return comments."""
        resp = api.get(f"{base_url}/posts/1/comments")
        assert resp.status_code == 200
        data = resp.json()
        assert isinstance(data, list)
        assert len(data) > 0
        assert "email" in data[0]

    def test_all_comments(self, api, base_url):
        """GET /comments should return 500 comments."""
        resp = api.get(f"{base_url}/comments")
        assert resp.status_code == 200
        assert len(resp.json()) == 500


class TestGetUsers:
    """Tests for GET /users endpoints."""

    def test_get_all_users(self, api, base_url):
        """GET /users should return 10 users."""
        resp = api.get(f"{base_url}/users")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 10, f"Expected 10 users, got {len(data)}"

    @pytest.mark.parametrize("user_id,expected_name", [
        (1, "Leanne Graham"),
        (2, "Ervin Howell"),
        (3, "Clementine Bauch"),
    ])
    def test_get_user_by_id(self, api, base_url, user_id, expected_name):
        """GET /users/{id} should return the correct user."""
        resp = api.get(f"{base_url}/users/{user_id}")
        assert resp.status_code == 200
        assert resp.json()["name"] == expected_name


class TestResponseSchema:
    """Test response body schema/structure."""

    def test_post_response_has_required_keys(self, api, base_url):
        """Each post must have userId, id, title, body."""
        resp = api.get(f"{base_url}/posts/1")
        post = resp.json()
        expected_keys = {"userId", "id", "title", "body"}
        assert expected_keys.issubset(post.keys()), f"Missing keys in post response"

    def test_comment_response_has_required_keys(self, api, base_url):
        """Each comment must have postId, id, name, email, body."""
        resp = api.get(f"{base_url}/comments/1")
        comment = resp.json()
        expected_keys = {"postId", "id", "name", "email", "body"}
        assert expected_keys.issubset(comment.keys()), f"Missing keys in comment response"
