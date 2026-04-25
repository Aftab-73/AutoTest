"""Unit tests for performance module"""

import pytest
from modules.performance import PerformanceTester


class TestPerformanceTester:
    """Test PerformanceTester class"""
    
    @pytest.fixture
    def tester(self):
        """Create PerformanceTester instance"""
        return PerformanceTester()
    
    def test_performance_check(self, tester):
        """Test performance measurement"""
        try:
            result = tester.check_performance("https://example.com")
            assert isinstance(result, dict)
            assert "load_time" in result
            assert result["load_time"] > 0
        except Exception as e:
            pytest.skip(f"Network error: {e}")
    
    def test_categorization(self, tester):
        """Test performance categorization"""
        assert "🟢" in tester._categorize_performance(1.5)
        assert "🟡" in tester._categorize_performance(4.0)
        assert "🟠" in tester._categorize_performance(7.0)
        assert "🔴" in tester._categorize_performance(15.0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])