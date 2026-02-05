"""Base scraper class with common functionality."""

import logging
import time
from abc import ABC, abstractmethod
from typing import Optional

import requests
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_exponential

from src.models import WellnessResource

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """Base class for all wellness resource scrapers."""

    # Default headers to mimic a browser request
    DEFAULT_HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
    }

    def __init__(
        self,
        rate_limit: float = 1.0,
        timeout: int = 30,
        headers: Optional[dict] = None,
    ):
        """
        Initialize the base scraper.

        Args:
            rate_limit: Minimum seconds between requests
            timeout: Request timeout in seconds
            headers: Optional custom headers
        """
        self.rate_limit = rate_limit
        self.timeout = timeout
        self.headers = headers or self.DEFAULT_HEADERS
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self._last_request_time = 0

    def _wait_for_rate_limit(self):
        """Ensure we respect rate limiting between requests."""
        elapsed = time.time() - self._last_request_time
        if elapsed < self.rate_limit:
            time.sleep(self.rate_limit - elapsed)
        self._last_request_time = time.time()

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        """
        Fetch a page and return a BeautifulSoup object.

        Args:
            url: The URL to fetch

        Returns:
            BeautifulSoup object or None if fetch fails
        """
        self._wait_for_rate_limit()

        try:
            logger.info(f"Fetching: {url}")
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            return BeautifulSoup(response.text, "lxml")
        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            raise

    def extract_text(self, element, default: str = "") -> str:
        """Safely extract text from a BeautifulSoup element."""
        if element is None:
            return default
        return element.get_text(strip=True)

    def extract_href(self, element, base_url: str = "") -> Optional[str]:
        """Safely extract href from an anchor element."""
        if element is None:
            return None
        href = element.get("href", "")
        if href.startswith("/"):
            return base_url.rstrip("/") + href
        return href if href else None

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the name of this scraper."""
        pass

    @property
    @abstractmethod
    def source_urls(self) -> list[str]:
        """Return the list of URLs this scraper will process."""
        pass

    @abstractmethod
    def scrape(self) -> list[WellnessResource]:
        """
        Scrape resources from configured sources.

        Returns:
            List of WellnessResource objects
        """
        pass

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(rate_limit={self.rate_limit})"
