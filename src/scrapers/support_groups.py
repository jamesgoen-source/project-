"""Scraper for men's support groups and organizations."""

import logging
from typing import Optional

from bs4 import BeautifulSoup

from src.models import WellnessResource, ResourceCategory
from src.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class SupportGroupsScraper(BaseScraper):
    """Scraper for men's support groups and wellness organizations."""

    # Known support groups and organizations for men
    SOURCES = {
        "mankind_project": {
            "url": "https://mankindproject.org/",
            "base_url": "https://mankindproject.org",
        },
        "evryman": {
            "url": "https://evryman.com/",
            "base_url": "https://evryman.com",
        },
        "dad_central": {
            "url": "https://www.fatherhood.gov/",
            "base_url": "https://www.fatherhood.gov",
        },
        "mens_sheds": {
            "url": "https://usmenssheds.us/",
            "base_url": "https://usmenssheds.us",
        },
        "veterans_crisis": {
            "url": "https://www.veteranscrisisline.net/",
            "base_url": "https://www.veteranscrisisline.net",
        },
        "aa": {
            "url": "https://www.aa.org/",
            "base_url": "https://www.aa.org",
        },
    }

    @property
    def name(self) -> str:
        return "Support Groups and Organizations Scraper"

    @property
    def source_urls(self) -> list[str]:
        return [source["url"] for source in self.SOURCES.values()]

    def scrape(self) -> list[WellnessResource]:
        """Scrape support group resources from all configured sources."""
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

        # Route to appropriate parser based on source
        parser_method = getattr(self, f"_parse_{source_name}", None)
        if parser_method:
            return parser_method(base_url)
        else:
            try:
                soup = self.fetch_page(url)
                if soup is None:
                    return []
                return self._parse_generic(soup, base_url, source_name)
            except Exception as e:
                logger.error(f"Failed to scrape {source_name}: {e}")
                return []

    def _parse_generic(
        self, soup: BeautifulSoup, base_url: str, source_name: str
    ) -> list[WellnessResource]:
        """Generic parser for support group sites."""
        resources = []

        # Main resource for the organization
        title_elem = soup.find("title")
        title = self.extract_text(title_elem) if title_elem else source_name

        meta_desc = soup.find("meta", attrs={"name": "description"})
        description = meta_desc.get("content") if meta_desc else None

        resources.append(
            WellnessResource(
                title=title.split("|")[0].strip() if "|" in title else title,
                url=base_url,
                description=description,
                category=ResourceCategory.SUPPORT_GROUPS,
                source=source_name,
                tags=["support_group", "men"],
            )
        )

        return resources

    def _parse_mankind_project(self, base_url: str) -> list[WellnessResource]:
        """Parse ManKind Project resources."""
        return [
            WellnessResource(
                title="The ManKind Project",
                url=base_url,
                description=(
                    "The ManKind Project is a nonprofit training and education "
                    "organization offering programs for men to develop lives of "
                    "integrity, accountability, and connection. Hosts New Warrior "
                    "Training Adventure weekends and ongoing integration groups."
                ),
                category=ResourceCategory.SUPPORT_GROUPS,
                source="mankind_project",
                organization="The ManKind Project",
                is_free=False,
                tags=["personal_growth", "men_groups", "community", "training"],
            ),
            WellnessResource(
                title="ManKind Project Integration Groups (I-Groups)",
                url=f"{base_url}/mens-groups/",
                description=(
                    "Weekly peer support groups for men to practice emotional "
                    "intelligence, authentic communication, and personal accountability. "
                    "Available in communities worldwide and online."
                ),
                category=ResourceCategory.SUPPORT_GROUPS,
                source="mankind_project",
                organization="The ManKind Project",
                is_free=True,
                tags=["peer_support", "weekly_meetings", "emotional_intelligence"],
            ),
        ]

    def _parse_evryman(self, base_url: str) -> list[WellnessResource]:
        """Parse EVRYMAN resources."""
        return [
            WellnessResource(
                title="EVRYMAN",
                url=base_url,
                description=(
                    "EVRYMAN provides men's groups and retreats focused on emotional "
                    "awareness, healthy relationships, and personal development. "
                    "Offers online groups, in-person meetups, and intensive retreats."
                ),
                category=ResourceCategory.SUPPORT_GROUPS,
                source="evryman",
                organization="EVRYMAN",
                is_free=False,
                tags=["men_groups", "retreats", "emotional_wellness", "relationships"],
            ),
            WellnessResource(
                title="EVRYMAN Online Groups",
                url=f"{base_url}/groups/",
                description=(
                    "Weekly online men's groups facilitated by trained leaders. "
                    "Focus on emotional literacy, vulnerability, and building "
                    "meaningful connections with other men."
                ),
                category=ResourceCategory.SUPPORT_GROUPS,
                source="evryman",
                organization="EVRYMAN",
                is_free=False,
                tags=["online_groups", "weekly", "emotional_support"],
            ),
        ]

    def _parse_dad_central(self, base_url: str) -> list[WellnessResource]:
        """Parse Fatherhood.gov resources."""
        return [
            WellnessResource(
                title="Fatherhood.gov",
                url=base_url,
                description=(
                    "The official U.S. government resource for fathers. Provides "
                    "tips, activities, and resources to help dads be more involved "
                    "in their children's lives."
                ),
                category=ResourceCategory.FATHERHOOD,
                source="dad_central",
                organization="U.S. Department of Health and Human Services",
                is_free=True,
                tags=["fatherhood", "parenting", "government", "family"],
            ),
            WellnessResource(
                title="National Responsible Fatherhood Clearinghouse",
                url=f"{base_url}/for-dads",
                description=(
                    "Resources and information for fathers including tips on "
                    "child development, co-parenting, financial responsibility, "
                    "and building strong relationships with children."
                ),
                category=ResourceCategory.FATHERHOOD,
                source="dad_central",
                organization="NRFC",
                is_free=True,
                tags=["fatherhood", "resources", "parenting_tips"],
            ),
            WellnessResource(
                title="Fatherhood Programs Locator",
                url=f"{base_url}/fatherhood-programs",
                description=(
                    "Find local fatherhood programs and support services in your area. "
                    "Includes parenting classes, job training, and family support services."
                ),
                category=ResourceCategory.FATHERHOOD,
                source="dad_central",
                organization="NRFC",
                is_free=True,
                tags=["local_programs", "support_services", "fatherhood"],
            ),
        ]

    def _parse_mens_sheds(self, base_url: str) -> list[WellnessResource]:
        """Parse US Men's Sheds resources."""
        return [
            WellnessResource(
                title="US Men's Sheds Association",
                url=base_url,
                description=(
                    "Men's Sheds are community spaces where men can connect, converse "
                    "and create. The 'Shed' is a place to pursue hobbies, build projects, "
                    "and share skills while reducing isolation and improving wellbeing. "
                    "Particularly beneficial for older men and retirees."
                ),
                category=ResourceCategory.SUPPORT_GROUPS,
                source="mens_sheds",
                organization="US Men's Sheds Association",
                is_free=True,
                tags=["community", "hobbies", "social_connection", "older_men"],
            ),
            WellnessResource(
                title="Find a Men's Shed Near You",
                url=f"{base_url}/find-a-shed/",
                description=(
                    "Locate Men's Shed chapters across the United States. Each shed "
                    "offers unique activities from woodworking to gardening to "
                    "community projects."
                ),
                category=ResourceCategory.SUPPORT_GROUPS,
                source="mens_sheds",
                organization="US Men's Sheds Association",
                is_free=True,
                tags=["local_groups", "community", "activities"],
            ),
        ]

    def _parse_veterans_crisis(self, base_url: str) -> list[WellnessResource]:
        """Parse Veterans Crisis Line resources."""
        return [
            WellnessResource(
                title="Veterans Crisis Line",
                url=base_url,
                description=(
                    "The Veterans Crisis Line connects Veterans and Service members "
                    "in crisis and their families and friends with qualified, caring "
                    "Department of Veterans Affairs responders through a confidential "
                    "toll-free hotline, online chat, or text."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="veterans_crisis",
                organization="U.S. Department of Veterans Affairs",
                phone="1-800-273-8255 (Press 1)",
                is_free=True,
                tags=["veterans", "crisis", "mental_health", "24/7", "military"],
            ),
            WellnessResource(
                title="Veterans Crisis Line Chat",
                url=f"{base_url}/get-help-now/chat/",
                description=(
                    "Confidential online chat support for Veterans, Service members, "
                    "and their families. Available 24/7 with trained responders."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="veterans_crisis",
                organization="VA",
                is_free=True,
                tags=["veterans", "chat", "online_support", "24/7"],
            ),
            WellnessResource(
                title="VA Mental Health Services",
                url="https://www.va.gov/health-care/health-needs-conditions/mental-health/",
                description=(
                    "Comprehensive mental health services available to Veterans through "
                    "VA health care including counseling, therapy, medication management, "
                    "and specialized programs for PTSD and substance abuse."
                ),
                category=ResourceCategory.MENTAL_HEALTH,
                source="veterans_crisis",
                organization="VA",
                is_free=True,
                tags=["veterans", "mental_health", "ptsd", "therapy"],
            ),
        ]

    def _parse_aa(self, base_url: str) -> list[WellnessResource]:
        """Parse Alcoholics Anonymous resources."""
        return [
            WellnessResource(
                title="Alcoholics Anonymous (AA)",
                url=base_url,
                description=(
                    "Alcoholics Anonymous is an international fellowship of people "
                    "who have had a drinking problem. It is nonprofessional, self-supporting, "
                    "multiracial, apolitical, and available almost everywhere. "
                    "Membership is open to anyone who wants to stop drinking."
                ),
                category=ResourceCategory.ADDICTION_RECOVERY,
                source="aa",
                organization="Alcoholics Anonymous World Services",
                is_free=True,
                tags=["addiction", "alcohol", "recovery", "12_step", "support_group"],
            ),
            WellnessResource(
                title="Find an AA Meeting",
                url=f"{base_url}/find-aa/",
                description=(
                    "Search for AA meetings near you. Includes in-person meetings, "
                    "online meetings, and specialized meetings for specific groups. "
                    "Men's meetings available in many locations."
                ),
                category=ResourceCategory.ADDICTION_RECOVERY,
                source="aa",
                organization="AA",
                is_free=True,
                tags=["meetings", "local", "support", "recovery"],
            ),
            WellnessResource(
                title="AA Big Book Online",
                url=f"{base_url}/the-big-book/",
                description=(
                    "The basic text of Alcoholics Anonymous, describing how members "
                    "recovered from alcoholism. Available to read online for free."
                ),
                category=ResourceCategory.ADDICTION_RECOVERY,
                source="aa",
                organization="AA",
                is_free=True,
                tags=["literature", "recovery", "12_step"],
            ),
        ]
