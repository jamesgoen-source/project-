"""Scraper for mental health resources for men."""

import logging
from typing import Optional

from bs4 import BeautifulSoup

from src.models import WellnessResource, ResourceCategory
from src.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class MentalHealthScraper(BaseScraper):
    """Scraper for men's mental health resources."""

    # Known mental health resource directories and organizations
    SOURCES = {
        "mentalhealth_gov": {
            "url": "https://www.mentalhealth.gov/get-help/immediate-help",
            "base_url": "https://www.mentalhealth.gov",
        },
        "samhsa": {
            "url": "https://www.samhsa.gov/find-help/national-helpline",
            "base_url": "https://www.samhsa.gov",
        },
        "nami": {
            "url": "https://www.nami.org/support-education",
            "base_url": "https://www.nami.org",
        },
        "movember": {
            "url": "https://movember.com/mens-health/mental-health",
            "base_url": "https://movember.com",
        },
        "headsupguys": {
            "url": "https://headsupguys.org/",
            "base_url": "https://headsupguys.org",
        },
    }

    @property
    def name(self) -> str:
        return "Mental Health Resources Scraper"

    @property
    def source_urls(self) -> list[str]:
        return [source["url"] for source in self.SOURCES.values()]

    def scrape(self) -> list[WellnessResource]:
        """Scrape mental health resources from all configured sources."""
        resources = []

        for source_name, source_info in self.SOURCES.items():
            try:
                logger.info(f"Scraping {source_name}...")
                source_resources = self._scrape_source(source_name, source_info)
                resources.extend(source_resources)
                logger.info(f"Found {len(source_resources)} resources from {source_name}")
            except Exception as e:
                logger.error(f"Error scraping {source_name}: {e}")

        return resources

    def _scrape_source(self, source_name: str, source_info: dict) -> list[WellnessResource]:
        """Scrape a single source."""
        url = source_info["url"]
        base_url = source_info["base_url"]

        try:
            soup = self.fetch_page(url)
            if soup is None:
                return []

            # Route to appropriate parser based on source
            parser_method = getattr(self, f"_parse_{source_name}", None)
            if parser_method:
                return parser_method(soup, base_url)
            else:
                return self._parse_generic(soup, base_url, source_name)
        except Exception as e:
            logger.error(f"Failed to scrape {source_name}: {e}")
            return []

    def _parse_generic(
        self, soup: BeautifulSoup, base_url: str, source_name: str
    ) -> list[WellnessResource]:
        """Generic parser for extracting links and descriptions."""
        resources = []

        # Look for resource links in common patterns
        for article in soup.find_all(["article", "div", "section"]):
            # Find headings that might indicate resources
            heading = article.find(["h1", "h2", "h3", "h4"])
            if not heading:
                continue

            title = self.extract_text(heading)
            if not title or len(title) < 3:
                continue

            # Find associated link
            link = heading.find("a") or article.find("a")
            href = self.extract_href(link, base_url) if link else base_url

            # Find description
            desc_elem = article.find(["p", "span", "div"])
            description = self.extract_text(desc_elem) if desc_elem else None

            # Filter for relevant content
            keywords = [
                "men", "male", "health", "support", "help", "crisis",
                "therapy", "counseling", "depression", "anxiety", "stress"
            ]
            content = f"{title} {description or ''}".lower()
            if any(kw in content for kw in keywords):
                resources.append(
                    WellnessResource(
                        title=title,
                        url=href or base_url,
                        description=description,
                        category=ResourceCategory.MENTAL_HEALTH,
                        source=source_name,
                        tags=["mental_health", "men"],
                    )
                )

        return resources

    def _parse_headsupguys(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse HeadsUpGuys - dedicated men's mental health resource."""
        resources = []

        # HeadsUpGuys main resource
        resources.append(
            WellnessResource(
                title="HeadsUpGuys - Men's Depression Support",
                url=base_url,
                description=(
                    "HeadsUpGuys is a resource for men fighting depression. "
                    "Provides practical tips, information about symptoms, and "
                    "strategies for recovery specifically tailored for men."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="headsupguys",
                organization="HeadsUpGuys",
                is_free=True,
                tags=["depression", "men", "mental_health", "self_help"],
            )
        )

        # Look for tool cards or resource sections
        for card in soup.find_all("div", class_=lambda x: x and "card" in x.lower() if x else False):
            title_elem = card.find(["h2", "h3", "h4"])
            if not title_elem:
                continue

            title = self.extract_text(title_elem)
            link = card.find("a")
            href = self.extract_href(link, base_url)
            desc_elem = card.find("p")
            description = self.extract_text(desc_elem) if desc_elem else None

            if title and href:
                resources.append(
                    WellnessResource(
                        title=title,
                        url=href,
                        description=description,
                        category=ResourceCategory.MENTAL_HEALTH,
                        source="headsupguys",
                        is_free=True,
                        tags=["depression", "men", "mental_health"],
                    )
                )

        return resources

    def _parse_movember(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse Movember mental health resources."""
        resources = []

        # Main Movember mental health resource
        resources.append(
            WellnessResource(
                title="Movember - Men's Mental Health Resources",
                url=f"{base_url}/mens-health/mental-health",
                description=(
                    "Movember provides resources and support for men's mental health, "
                    "including information on depression, anxiety, and suicide prevention. "
                    "Focuses on changing the face of men's health."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="movember",
                organization="Movember Foundation",
                is_free=True,
                tags=["mental_health", "men", "awareness", "prevention"],
            )
        )

        # Parse content sections
        for section in soup.find_all(["section", "div"], class_=lambda x: x and any(
            c in x.lower() for c in ["content", "resource", "card"]
        ) if x else False):
            title_elem = section.find(["h2", "h3"])
            if not title_elem:
                continue

            title = self.extract_text(title_elem)
            desc_elem = section.find("p")
            description = self.extract_text(desc_elem) if desc_elem else None

            link = section.find("a")
            href = self.extract_href(link, base_url) if link else None

            if title and len(title) > 5:
                resources.append(
                    WellnessResource(
                        title=title,
                        url=href or f"{base_url}/mens-health/mental-health",
                        description=description,
                        category=ResourceCategory.MENTAL_HEALTH,
                        source="movember",
                        organization="Movember Foundation",
                        is_free=True,
                        tags=["mental_health", "men"],
                    )
                )

        return resources

    def _parse_nami(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse NAMI support and education resources."""
        resources = []

        # NAMI main resource
        resources.append(
            WellnessResource(
                title="NAMI - National Alliance on Mental Illness",
                url=base_url,
                description=(
                    "NAMI provides advocacy, education, support and public awareness "
                    "so that all individuals and families affected by mental illness "
                    "can build better lives."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="nami",
                organization="National Alliance on Mental Illness",
                phone="1-800-950-NAMI (6264)",
                is_free=True,
                tags=["mental_health", "support", "education", "advocacy"],
            )
        )

        # Find program cards
        for card in soup.find_all(["div", "article"]):
            title_elem = card.find(["h2", "h3", "h4"])
            if not title_elem:
                continue

            title = self.extract_text(title_elem)
            if not title or len(title) < 3:
                continue

            # Skip navigation elements
            if any(skip in title.lower() for skip in ["menu", "nav", "footer"]):
                continue

            link = card.find("a")
            href = self.extract_href(link, base_url)
            desc_elem = card.find("p")
            description = self.extract_text(desc_elem) if desc_elem else None

            if title and (href or description):
                resources.append(
                    WellnessResource(
                        title=title,
                        url=href or f"{base_url}/support-education",
                        description=description,
                        category=ResourceCategory.MENTAL_HEALTH,
                        source="nami",
                        organization="NAMI",
                        is_free=True,
                        tags=["mental_health", "support"],
                    )
                )

        return resources

    def _parse_samhsa(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse SAMHSA National Helpline resources."""
        resources = [
            WellnessResource(
                title="SAMHSA National Helpline",
                url=f"{base_url}/find-help/national-helpline",
                description=(
                    "SAMHSA's National Helpline is a free, confidential, 24/7, "
                    "365-day-a-year treatment referral and information service "
                    "for individuals and families facing mental and/or substance "
                    "use disorders."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="samhsa",
                organization="Substance Abuse and Mental Health Services Administration",
                phone="1-800-662-4357",
                is_free=True,
                tags=["helpline", "mental_health", "substance_abuse", "24/7"],
            )
        ]

        return resources

    def _parse_mentalhealth_gov(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse MentalHealth.gov resources."""
        resources = [
            WellnessResource(
                title="MentalHealth.gov - Get Immediate Help",
                url=f"{base_url}/get-help/immediate-help",
                description=(
                    "If you or someone you know is in crisis, get immediate help. "
                    "This page provides resources for immediate mental health support "
                    "including suicide prevention hotlines and crisis services."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="mentalhealth_gov",
                organization="U.S. Department of Health and Human Services",
                is_free=True,
                tags=["crisis", "help", "government", "mental_health"],
            ),
            WellnessResource(
                title="988 Suicide and Crisis Lifeline",
                url="https://988lifeline.org/",
                description=(
                    "The 988 Suicide and Crisis Lifeline provides 24/7, free and "
                    "confidential support for people in distress, prevention and "
                    "crisis resources."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="mentalhealth_gov",
                organization="988 Lifeline",
                phone="988",
                is_free=True,
                tags=["crisis", "suicide_prevention", "24/7", "helpline"],
            ),
        ]

        return resources
