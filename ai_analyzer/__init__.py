"""Test data factory — generates parameterized test data for API tests."""
import random
import string


class TestDataFactory:
    """Factory for generating test data."""

    @staticmethod
    def random_string(length: int = 10) -> str:
        return "".join(random.choices(string.ascii_letters, k=length))

    @staticmethod
    def random_email() -> str:
        return f"test.{random.randint(1, 9999)}@example.com"

    @staticmethod
    def generate_post(user_id: int = 1) -> dict:
        return {
            "title": f"Test Post: {TestDataFactory.random_string(8)}",
            "body": f"Auto-generated body: {TestDataFactory.random_string(20)}",
            "userId": user_id,
        }

    @staticmethod
    def generate_comment(post_id: int = 1) -> dict:
        return {
            "name": f"Commenter {TestDataFactory.random_string(5)}",
            "email": TestDataFactory.random_email(),
            "body": f"Test comment body: {TestDataFactory.random_string(15)}",
        }

    @staticmethod
    def invalid_posts() -> list:
        """Generate invalid post payloads for negative testing."""
        return [
            {},  # Empty
            {"title": "No body"},  # Missing required fields
            {"body": "No title"},
            {"title": "", "body": "", "userId": "not-a-number"},  # Wrong types
            {"title": "A" * 1000, "body": "Overly long title", "userId": 1},  # Very long
        ]

    @staticmethod
    def boundary_post_ids() -> list:
        """Generate boundary post IDs for testing."""
        return [0, 1, 100, 101, 999999]
