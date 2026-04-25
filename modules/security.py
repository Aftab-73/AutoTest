"""Security scanning module - checks security headers and vulnerabilities"""

from typing import List, Dict
import requests
from config import REQUEST_TIMEOUT, USER_AGENT, SECURITY_HEADERS
from utils.logger import logger


class SecurityScanner:
    """Scan website for security vulnerabilities"""
    
    def __init__(self, timeout: int = REQUEST_TIMEOUT):
        self.timeout = timeout
        self.headers = {"User-Agent": USER_AGENT}
    
    def _check_headers(self, response_headers: dict) -> Dict[str, List[str]]:
        """Check for missing security headers"""
        missing = []
        present = []
        
        for header in SECURITY_HEADERS:
            if header not in response_headers:
                missing.append(f"Missing: {header}")
                logger.warning(f"⚠️ Missing security header: {header}")
            else:
                present.append(f"✅ {header}")
                logger.debug(f"✅ Found security header: {header}")
        
        return {"missing": missing, "present": present}
    
    def _check_https(self, url: str) -> bool:
        """Check if site uses HTTPS"""
        is_https = url.startswith("https://")
        status = "✅ HTTPS enabled" if is_https else "❌ No HTTPS"
        logger.info(status)
        return is_https
    
    def check_security(self, url: str) -> Dict[str, List[str]]:
        """Main security check"""
        try:
            logger.info(f"🔐 Starting security scan for {url}")
            
            # Validate URL
            if not url.startswith(('http://', 'https://')):
                raise ValueError("URL must start with http:// or https://")
            
            # Fetch page
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            # Perform checks
            header_check = self._check_headers(response.headers)
            https_check = self._check_https(url)
            
            # Combine results
            all_issues = header_check["missing"]
            if not https_check:
                all_issues.append("❌ HTTPS not enabled")
            
            logger.info(f"✅ Security scan complete: {len(all_issues)} issues found")
            return {
                "issues": all_issues,
                "headers_present": header_check["present"],
                "https_enabled": https_check
            }
        
        except requests.RequestException as e:
            logger.error(f"❌ Security scan failed: {e}")
            raise
        except Exception as e:
            logger.error(f"❌ Unexpected error: {e}")
            raise


def check_security(url: str) -> List[str]:
    """Convenience function - returns issues only"""
    scanner = SecurityScanner()
    result = scanner.check_security(url)
    return result["issues"]