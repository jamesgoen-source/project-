"""Manager for coordinating multiple scrapers."""

import logging
from typing import Optional

from src.models import WellnessResource, ResourceCategory
from src.scrapers import MentalHealthScraper, PhysicalHealthScraper, SupportGroupsScraper
from src.exporters import JSONExporter, CSVExporter, ExcelExporter

logger = logging.getLogger(__name__)


class ScraperManager:
    """Coordinates multiple scrapers and manages data export."""

    SCRAPERS = {
        "mental_health": MentalHealthScraper,
        "physical_health": PhysicalHealthScraper,
        "support_groups": SupportGroupsScraper,
    }

    EXPORTERS = {
        "json": JSONExporter,
        "csv": CSVExporter,
        "excel": ExcelExporter,
    }

    def __init__(self, rate_limit: float = 1.0, output_dir: str = "data"):
        """
        Initialize the scraper manager.

        Args:
            rate_limit: Seconds between requests for each scraper
            output_dir: Directory to save exported files
        """
        self.rate_limit = rate_limit
        self.output_dir = output_dir
        self.resources: list[WellnessResource] = []

    def run_all_scrapers(self) -> list[WellnessResource]:
        """
        Run all available scrapers.

        Returns:
            Combined list of all scraped resources
        """
        self.resources = []

        for scraper_name, scraper_class in self.SCRAPERS.items():
            logger.info(f"Running {scraper_name} scraper...")
            try:
                scraper = scraper_class(rate_limit=self.rate_limit)
                resources = scraper.scrape()
                self.resources.extend(resources)
                logger.info(f"{scraper_name}: Found {len(resources)} resources")
            except Exception as e:
                logger.error(f"Error running {scraper_name} scraper: {e}")

        logger.info(f"Total resources scraped: {len(self.resources)}")
        return self.resources

    def run_scraper(self, scraper_name: str) -> list[WellnessResource]:
        """
        Run a specific scraper.

        Args:
            scraper_name: Name of the scraper to run

        Returns:
            List of scraped resources
        """
        if scraper_name not in self.SCRAPERS:
            raise ValueError(
                f"Unknown scraper: {scraper_name}. "
                f"Available: {list(self.SCRAPERS.keys())}"
            )

        scraper_class = self.SCRAPERS[scraper_name]
        scraper = scraper_class(rate_limit=self.rate_limit)
        resources = scraper.scrape()
        self.resources.extend(resources)

        return resources

    def filter_by_category(
        self, category: ResourceCategory
    ) -> list[WellnessResource]:
        """Filter resources by category."""
        return [r for r in self.resources if r.category == category]

    def filter_free_resources(self) -> list[WellnessResource]:
        """Filter to only free resources."""
        return [r for r in self.resources if r.is_free is True]

    def search_resources(self, query: str) -> list[WellnessResource]:
        """
        Search resources by title or description.

        Args:
            query: Search query string

        Returns:
            List of matching resources
        """
        query_lower = query.lower()
        results = []

        for resource in self.resources:
            searchable = f"{resource.title} {resource.description or ''}"
            if query_lower in searchable.lower():
                results.append(resource)

        return results

    def export(
        self,
        format: str = "json",
        filename: str = "mens_wellness_resources",
        resources: Optional[list[WellnessResource]] = None,
    ) -> str:
        """
        Export resources to a file.

        Args:
            format: Export format (json, csv, excel)
            filename: Output filename (without extension)
            resources: Optional specific resources to export (defaults to all)

        Returns:
            Path to the exported file
        """
        if format not in self.EXPORTERS:
            raise ValueError(
                f"Unknown format: {format}. Available: {list(self.EXPORTERS.keys())}"
            )

        exporter_class = self.EXPORTERS[format]
        exporter = exporter_class(output_dir=self.output_dir)

        resources_to_export = resources if resources is not None else self.resources
        output_path = exporter.export(resources_to_export, filename)

        logger.info(f"Exported {len(resources_to_export)} resources to {output_path}")
        return str(output_path)

    def get_summary(self) -> dict:
        """Get a summary of scraped resources."""
        summary = {
            "total": len(self.resources),
            "by_category": {},
            "by_source": {},
            "free_resources": len(self.filter_free_resources()),
        }

        for resource in self.resources:
            # Count by category
            category = resource.category.value
            summary["by_category"][category] = (
                summary["by_category"].get(category, 0) + 1
            )

            # Count by source
            source = resource.source
            summary["by_source"][source] = summary["by_source"].get(source, 0) + 1

        return summary
