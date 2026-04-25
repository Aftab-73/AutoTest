"""Link checker module - validates all links on a website"""

from typing import Tuple, List, Set
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from config import REQUEST_TIMEOUT, USER_AGENT, REQUEST_RETRIES
from utils.logger import logger


class LinkChecker:
    """Check validity of links on a webpage"""
    
    def __init__(self, timeout: int = REQUEST_TIMEOUT):
        self.timeout = timeout
        self.headers = {"User-Agent": USER_AGENT}
        self.session = requests.Session()
    
    def _fetch_page(self, url: str) -> str:
        """Fetch webpage content with error handling"""
        try:
            response = self.session.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            logger.info(f"✅ Successfully fetched {url}")
            return response.text
        except requests.Timeout:
            logger.error(f"❌ Timeout while fetching {url}")
            raise
        except requests.RequestException as e:
            logger.error(f"❌ Failed to fetch {url}: {e}")
            raise
    
    def _extract_links(self, base_url: str, html: str) -> Set[str]:
        """Extract and normalize links from HTML"""
        try:
            soup = BeautifulSoup(html, "html.parser")
            raw_links = [a.get("href") for a in soup.find_all("a") if a.get("href")]
            
            # Normalize links
            links = set()
            for link in raw_links:
                try:
                    normalized = urljoin(base_url, link)
                    # Skip javascript, mailto, etc.
                    if normalized.startswith(('http://', 'https://')):
                        links.add(normalized)
                except Exception as e:
                    logger.warning(f"⚠️ Could not normalize link {link}: {e}")
            
            logger.info(f"📊 Extracted {len(links)} unique links from {base_url}")
            return links
        except Exception as e:
            logger.error(f"❌ Error parsing HTML: {e}")
            raise
    
    def _check_link_status(self, url: str) -> Tuple[str, int, str]:
        """Check single link status"""
        try:
            response = self.session.head(url, headers=self.headers, timeout=self.timeout, allow_redirects=True)
            status = response.status_code
            status_text = "✅ Working" if status < 400 else "❌ Broken"
            return url, status, status_text
        except requests.RequestException as e:
            logger.warning(f"⚠️ Error checking {url}: {e}")
            return url, 0, f"❌ Error: {str(e)[:50]}"
    
    def check_links(self, base_url: str) -> Tuple[List[str], List[str]]:
        """Main method to check all links"""
        try:
            logger.info(f"🔍 Starting link check for {base_url}")
            
            # Validate URL format
            if not base_url.startswith(('http://', 'https://')):
                raise ValueError("URL must start with http:// or https://")
            
            # Fetch and extract
            html = self._fetch_page(base_url)
            links = self._extract_links(base_url, html)
            
            if not links:
                logger.warning(f"⚠️ No links found on {base_url}")
                return [], []
            
            working, broken = [], []
            
            for link in links:
                _, status, _ = self._check_link_status(link)
                if status >= 400 or status == 0:
                    broken.append(link)
                else:
                    working.append(link)
            
            logger.info(f"✅ Link check complete: {len(working)} working, {len(broken)} broken")
            return working, broken
        
        except Exception as e:
            logger.error(f"❌ Link checker failed: {e}")
            raise


def check_links(base_url: str) -> Tuple[List[str], List[str]]:
    """Convenience function"""
    checker = LinkChecker()
    return checker.check_links(base_url)