"""Performance testing module - measures website load time"""

import time
from typing import Dict
import requests
from config import REQUEST_TIMEOUT, USER_AGENT
from utils.logger import logger


class PerformanceTester:
    """Test website performance metrics"""
    
    def __init__(self, timeout: int = REQUEST_TIMEOUT):
        self.timeout = timeout
        self.headers = {"User-Agent": USER_AGENT}
    
    def _categorize_performance(self, load_time: float) -> str:
        """Categorize load time performance"""
        from config import PERFORMANCE_THRESHOLDS
        
        if load_time < PERFORMANCE_THRESHOLDS["excellent"]:
            return "🟢 Excellent"
        elif load_time < PERFORMANCE_THRESHOLDS["good"]:
            return "🟡 Good"
        elif load_time < PERFORMANCE_THRESHOLDS["acceptable"]:
            return "🟠 Acceptable"
        else:
            return "🔴 Slow"
    
    def check_performance(self, url: str) -> Dict[str, float | str]:
        """Measure website load time"""
        try:
            logger.info(f"⏱️ Testing performance for {url}")
            
            # Validate URL
            if not url.startswith(('http://', 'https://')):
                raise ValueError("URL must start with http:// or https://")
            
            # Measure load time
            start_time = time.time()
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            load_time = round(time.time() - start_time, 2)
            
            # Validate response
            response.raise_for_status()
            
            category = self._categorize_performance(load_time)
            logger.info(f"✅ Load time: {load_time}s ({category})")
            
            return {
                "load_time": load_time,
                "category": category,
                "status_code": response.status_code
            }
        
        except requests.Timeout:
            logger.error(f"❌ Timeout while testing {url}")
            raise
        except requests.RequestException as e:
            logger.error(f"❌ Performance test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"❌ Unexpected error: {e}")
            raise


def check_performance(url: str) -> float:
    """Convenience function - returns load time only"""
    tester = PerformanceTester()
    result = tester.check_performance(url)
    return result["load_time"]