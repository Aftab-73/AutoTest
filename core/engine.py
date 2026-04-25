"""Core testing engine - orchestrates all tests"""

from typing import Dict, Any
from modules.link_checker import check_links
from modules.performance import check_performance
from modules.security import check_security
from utils.logger import logger


class TestEngine:
    """Orchestrate all website tests"""
    
    def __init__(self):
        self.results = {}
    
    def _validate_url(self, url: str) -> str:
        """Validate and normalize URL"""
        if not url:
            raise ValueError("URL cannot be empty")
        
        if not url.startswith(('http://', 'https://')):
            url = f"https://{url}"
            logger.info(f"ℹ️ URL normalized to {url}")
        
        return url
    
    def run_full_test(self, url: str) -> Dict[str, Any]:
        """Run complete test suite"""
        try:
            logger.info("=" * 60)
            logger.info("🚀 STARTING FULL WEBSITE TEST")
            logger.info("=" * 60)
            
            # Validate URL
            url = self._validate_url(url)
            
            # Run tests
            logger.info("\n📍 Running Link Check...")
            working, broken = check_links(url)
            
            logger.info("\n⏱️ Running Performance Test...")
            load_time = check_performance(url)
            
            logger.info("\n🔐 Running Security Scan...")
            security_issues = check_security(url)
            
            # Compile results
            self.results = {
                "url": url,
                "load_time": load_time,
                "working_links": working,
                "broken_links": broken,
                "security_issues": security_issues,
                "total_links": len(working) + len(broken),
                "broken_links_count": len(broken),
                "working_links_count": len(working),
            }
            
            logger.info("\n" + "=" * 60)
            logger.info("✅ ALL TESTS COMPLETED SUCCESSFULLY")
            logger.info("=" * 60)
            
            return self.results
        
        except ValueError as e:
            logger.error(f"❌ Invalid input: {e}")
            raise
        except Exception as e:
            logger.error(f"❌ Test engine error: {e}")
            raise


def run_full_test(url: str) -> Dict[str, Any]:
    """Convenience function"""
    engine = TestEngine()
    return engine.run_full_test(url)