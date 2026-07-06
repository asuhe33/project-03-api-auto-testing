"""GET endpoint tests — posts, comments, users."""
import pytest


class TestGetPosts:
    """Tests for GET /posts endpoints."""

    def test_get_all_posts_returns_100(self, api, base_url):
        resp = api.get(f"{base_url}/posts")
        assert resp.status_code == 200
        data = resp.json()
        assert isinstance(data, list)
        assert len(data) == 100

    def test_get_post_by_id(self, api, base_url):
        resp = api.get(f"{base_url}/posts/1")
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == 1
        assert "title" in data
        assert "body" in data

    def test_get_post_not_found(self, api, base_url):
        resp = api.get(f"{base_url}/posts/99999")
        assert resp.status_code == 404

    def test_get_posts_pagination(self, api, base_url):
        resp = api.get(f"{base_url}/posts", params={"_page": 1, "_limit": 5})
        assert resp.status_code == 200
        assert len(resp.json()) <= 5


class TestGetComments:
    """Tests for GET /comments endpoints."""

    def test_comments_for_post(self, api, base_url):
        resp = api.get(f"{base_url}/posts/1/comments")
        assert resp.status_code == 200
        data = resp.json()
        assert isinstance(data, list)
        assert len(data) > 0
        assert "email" in data[0]

    def test_all_comments_returns_500(self, api, base_url):
        resp = api.get(f"{base_url}/comments")
        assert resp.status_code == 200
        assert len(resp.json()) == 500


class TestGetUsers:
    """Tests for GET /users endpoints."""

    def test_get_all_users_returns_10(self, api, base_url):
        resp = api.get(f"{base_url}/users")
        assert resp.status_code == 200
        assert len(resp.json()) == 10

    @pytest.mark.parametrize("uid,name", [
        (1, "Leanne Graham"),
        (2, "Ervin Howell"),
        (3, "Clementine Bauch"),
    ])
    def test_get_user_by_id(self, api, base_url, uid, name):
        resp = api.get(f"{base_url}/users/{uid}")
        assert resp.status_code == 200
        assert resp.json()["name"] == name


class TestResponseSchema:
    """Test response body structure."""

    def test_post_has_required_keys(self, api, base_url):
        resp = api.get(f"{base_url}/posts/1")
        keys = set(resp.json().keys())
        assert {"userId", "id", "title", "body"}.issubset(keys)

    def test_comment_has_required_keys(self, api, base_url):
        resp = api.get(f"{base_url}/comments/1")
        keys = set(resp.json().keys())
        assert {"postId", "id", "name", "email", "body"}.issubset(keys)

    def test_user_has_required_keys(self, api, base_url):
        resp = api.get(f"{base_url}/users/1")
        keys = set(resp.json().keys())
        assert {"id", "name", "email", "address", "company"}.issubset(keys)
