"""Scraper for physical health resources for men."""

import logging
from typing import Optional

from bs4 import BeautifulSoup

from src.models import WellnessResource, ResourceCategory
from src.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class PhysicalHealthScraper(BaseScraper):
    """Scraper for men's physical health resources."""

    # Known physical health resource directories and organizations
    SOURCES = {
        "mens_health_network": {
            "url": "https://www.menshealthnetwork.org/",
            "base_url": "https://www.menshealthnetwork.org",
        },
        "cdc_mens_health": {
            "url": "https://www.cdc.gov/men/index.htm",
            "base_url": "https://www.cdc.gov",
        },
        "nih_mens_health": {
            "url": "https://www.nih.gov/health-information/mens-health",
            "base_url": "https://www.nih.gov",
        },
        "prostate_cancer": {
            "url": "https://www.pcf.org/",
            "base_url": "https://www.pcf.org",
        },
        "heart_org": {
            "url": "https://www.heart.org/en/health-topics/consumer-healthcare/what-is-cardiovascular-disease",
            "base_url": "https://www.heart.org",
        },
    }

    @property
    def name(self) -> str:
        return "Physical Health Resources Scraper"

    @property
    def source_urls(self) -> list[str]:
        return [source["url"] for source in self.SOURCES.values()]

    def scrape(self) -> list[WellnessResource]:
        """Scrape physical health resources from all configured sources."""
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
        for article in soup.find_all(["article", "div", "section", "li"]):
            heading = article.find(["h1", "h2", "h3", "h4", "a"])
            if not heading:
                continue

            title = self.extract_text(heading)
            if not title or len(title) < 3:
                continue

            # Find associated link
            link = heading if heading.name == "a" else article.find("a")
            href = self.extract_href(link, base_url) if link else base_url

            # Find description
            desc_elem = article.find(["p", "span"])
            description = self.extract_text(desc_elem) if desc_elem else None

            # Filter for relevant health content
            keywords = [
                "men", "health", "fitness", "nutrition", "heart", "prostate",
                "cancer", "screening", "prevention", "exercise", "wellness"
            ]
            content = f"{title} {description or ''}".lower()
            if any(kw in content for kw in keywords):
                resources.append(
                    WellnessResource(
                        title=title[:200],  # Truncate long titles
                        url=href or base_url,
                        description=description[:500] if description else None,
                        category=ResourceCategory.PHYSICAL_HEALTH,
                        source=source_name,
                        tags=["physical_health", "men"],
                    )
                )

        return resources[:20]  # Limit results per source

    def _parse_mens_health_network(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse Men's Health Network resources."""
        resources = [
            WellnessResource(
                title="Men's Health Network",
                url=base_url,
                description=(
                    "Men's Health Network (MHN) is a national non-profit organization "
                    "whose mission is to reach men, boys, and their families where they "
                    "live, work, play, and pray with health awareness, disease prevention, "
                    "and wellness strategies."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="mens_health_network",
                organization="Men's Health Network",
                is_free=True,
                tags=["mens_health", "prevention", "awareness", "wellness"],
            ),
            WellnessResource(
                title="Blueprint for Men's Health Screening",
                url=f"{base_url}/library/blueprint",
                description=(
                    "Age-specific health screening guidelines and recommendations for men "
                    "covering important health tests and preventive care."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="mens_health_network",
                organization="Men's Health Network",
                is_free=True,
                tags=["screening", "prevention", "guidelines"],
            ),
        ]

        # Parse additional content
        for card in soup.find_all(["div", "article"], class_=lambda x: x and any(
            c in x.lower() for c in ["card", "feature", "resource"]
        ) if x else False):
            title_elem = card.find(["h2", "h3", "h4"])
            if not title_elem:
                continue

            title = self.extract_text(title_elem)
            link = card.find("a")
            href = self.extract_href(link, base_url)
            desc_elem = card.find("p")
            description = self.extract_text(desc_elem) if desc_elem else None

            if title and len(title) > 5:
                resources.append(
                    WellnessResource(
                        title=title,
                        url=href or base_url,
                        description=description,
                        category=ResourceCategory.PHYSICAL_HEALTH,
                        source="mens_health_network",
                        is_free=True,
                        tags=["mens_health"],
                    )
                )

        return resources

    def _parse_cdc_mens_health(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse CDC Men's Health resources."""
        resources = [
            WellnessResource(
                title="CDC Men's Health",
                url=f"{base_url}/men/index.htm",
                description=(
                    "CDC resources specifically focused on men's health issues including "
                    "heart disease, cancer, diabetes, and injury prevention. Provides "
                    "evidence-based health information and statistics."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="cdc_mens_health",
                organization="Centers for Disease Control and Prevention",
                is_free=True,
                tags=["government", "health", "prevention", "statistics"],
            ),
            WellnessResource(
                title="Leading Causes of Death in Males",
                url=f"{base_url}/men/lcod/index.htm",
                description=(
                    "Information about the leading causes of death among men in the "
                    "United States and strategies for prevention."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="cdc_mens_health",
                organization="CDC",
                is_free=True,
                tags=["statistics", "prevention", "awareness"],
            ),
        ]

        # Parse topic cards
        for card in soup.find_all("div", class_=lambda x: x and "card" in x.lower() if x else False):
            title_elem = card.find(["h2", "h3", "h4", "a"])
            if not title_elem:
                continue

            title = self.extract_text(title_elem)
            link = card.find("a")
            href = self.extract_href(link, base_url)

            if title and href:
                resources.append(
                    WellnessResource(
                        title=title,
                        url=href,
                        category=ResourceCategory.PHYSICAL_HEALTH,
                        source="cdc_mens_health",
                        organization="CDC",
                        is_free=True,
                        tags=["health", "government"],
                    )
                )

        return resources

    def _parse_prostate_cancer(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse Prostate Cancer Foundation resources."""
        resources = [
            WellnessResource(
                title="Prostate Cancer Foundation",
                url=base_url,
                description=(
                    "The Prostate Cancer Foundation (PCF) is the world's leading "
                    "philanthropic organization funding and accelerating prostate cancer "
                    "research. Provides patient resources, treatment information, and "
                    "support services."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="prostate_cancer",
                organization="Prostate Cancer Foundation",
                is_free=True,
                tags=["prostate_cancer", "research", "support", "treatment"],
            ),
            WellnessResource(
                title="Prostate Cancer Patient Guide",
                url=f"{base_url}/patient-resources/",
                description=(
                    "Comprehensive patient resources including treatment guides, "
                    "clinical trial information, and support resources for men "
                    "diagnosed with prostate cancer and their families."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="prostate_cancer",
                organization="Prostate Cancer Foundation",
                is_free=True,
                tags=["prostate_cancer", "patient_guide", "treatment"],
            ),
            WellnessResource(
                title="Prostate Cancer Screening Information",
                url=f"{base_url}/about-prostate-cancer/screening-testing/",
                description=(
                    "Information about PSA testing, screening recommendations, "
                    "and when to talk to your doctor about prostate cancer screening."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="prostate_cancer",
                organization="Prostate Cancer Foundation",
                is_free=True,
                tags=["screening", "psa", "early_detection"],
            ),
        ]

        return resources

    def _parse_heart_org(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse American Heart Association resources."""
        resources = [
            WellnessResource(
                title="American Heart Association - Heart Health",
                url=base_url,
                description=(
                    "The American Heart Association provides comprehensive resources "
                    "on cardiovascular health, including risk factors, prevention "
                    "strategies, and treatment information. Heart disease is the #1 "
                    "killer of men in the United States."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="heart_org",
                organization="American Heart Association",
                is_free=True,
                tags=["heart_health", "cardiovascular", "prevention"],
            ),
            WellnessResource(
                title="Know Your Risk Factors",
                url=f"{base_url}/en/health-topics/heart-attack/understand-your-risks-to-prevent-a-heart-attack",
                description=(
                    "Learn about the risk factors for heart disease and what you can "
                    "do to reduce your risk. Includes information on blood pressure, "
                    "cholesterol, diabetes, and lifestyle factors."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="heart_org",
                organization="American Heart Association",
                is_free=True,
                tags=["risk_factors", "prevention", "heart_attack"],
            ),
            WellnessResource(
                title="Healthy Living - AHA",
                url=f"{base_url}/en/healthy-living",
                description=(
                    "Resources for living a heart-healthy lifestyle including "
                    "nutrition guidelines, exercise recommendations, stress management, "
                    "and tips for quitting smoking."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="heart_org",
                organization="American Heart Association",
                is_free=True,
                tags=["lifestyle", "nutrition", "exercise", "wellness"],
            ),
        ]

        return resources

    def _parse_nih_mens_health(
        self, soup: BeautifulSoup, base_url: str
    ) -> list[WellnessResource]:
        """Parse NIH Men's Health resources."""
        resources = [
            WellnessResource(
                title="NIH - Men's Health Information",
                url=f"{base_url}/health-information/mens-health",
                description=(
                    "The National Institutes of Health provides research-based "
                    "health information for men covering a wide range of health "
                    "topics including cancer, heart disease, mental health, and aging."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="nih_mens_health",
                organization="National Institutes of Health",
                is_free=True,
                tags=["research", "government", "health_information"],
            ),
            WellnessResource(
                title="MedlinePlus - Men's Health",
                url="https://medlineplus.gov/menshealth.html",
                description=(
                    "MedlinePlus provides reliable, up-to-date health information "
                    "about men's health topics. Part of the National Library of Medicine."
                ),
                category=ResourceCategory.PHYSICAL_HEALTH,
                source="nih_mens_health",
                organization="National Library of Medicine",
                is_free=True,
                tags=["health_information", "government", "encyclopedia"],
            ),
        ]

        return resources
