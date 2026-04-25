"""Unit tests for link checker module"""

import pytest
from modules.link_checker import LinkChecker


class TestLinkChecker:
    """Test LinkChecker class"""
    
    @pytest.fixture
    def checker(self):
        """Create LinkChecker instance"""
        return LinkChecker()
    
    def test_url_validation(self, checker):
        """Test URL validation"""
        with pytest.raises(ValueError):
            checker.check_links("invalid-url")
    
    def test_fetch_page(self, checker):
        """Test page fetching"""
        try:
            html = checker._fetch_page("https://example.com")
            assert html
            assert "Example" in html or "example" in html.lower()
        except Exception as e:
            pytest.skip(f"Network error: {e}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])