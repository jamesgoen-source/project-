#!/usr/bin/env python3
"""
Men's Wellness Resources Web Scraper

A comprehensive web scraper for collecting men's well-being resources
including mental health, physical health, and support groups.
"""

import logging
import click
from datetime import datetime

from src.scraper_manager import ScraperManager
from src.models import ResourceCategory

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@click.group()
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose output")
def cli(verbose):
    """Men's Wellness Resources Web Scraper CLI."""
    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)


@cli.command()
@click.option(
    "--scraper",
    "-s",
    type=click.Choice(["all", "mental_health", "physical_health", "support_groups"]),
    default="all",
    help="Which scraper(s) to run",
)
@click.option(
    "--format",
    "-f",
    type=click.Choice(["json", "csv", "excel"]),
    default="json",
    help="Export format",
)
@click.option(
    "--output",
    "-o",
    default=None,
    help="Output filename (without extension)",
)
@click.option(
    "--rate-limit",
    "-r",
    type=float,
    default=1.0,
    help="Seconds between requests",
)
@click.option(
    "--output-dir",
    "-d",
    default="data",
    help="Output directory for exported files",
)
def scrape(scraper, format, output, rate_limit, output_dir):
    """Run the web scraper and export results."""
    click.echo(f"Starting Men's Wellness Resources Scraper...")
    click.echo(f"Rate limit: {rate_limit}s between requests")

    manager = ScraperManager(rate_limit=rate_limit, output_dir=output_dir)

    # Run scrapers
    if scraper == "all":
        click.echo("Running all scrapers...")
        manager.run_all_scrapers()
    else:
        click.echo(f"Running {scraper} scraper...")
        manager.run_scraper(scraper)

    # Display summary
    summary = manager.get_summary()
    click.echo(f"\n{'='*50}")
    click.echo(f"Scraping Complete!")
    click.echo(f"{'='*50}")
    click.echo(f"Total resources found: {summary['total']}")
    click.echo(f"Free resources: {summary['free_resources']}")
    click.echo(f"\nBy Category:")
    for category, count in sorted(summary["by_category"].items()):
        click.echo(f"  - {category}: {count}")
    click.echo(f"\nBy Source:")
    for source, count in sorted(summary["by_source"].items()):
        click.echo(f"  - {source}: {count}")

    # Export results
    if output is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output = f"mens_wellness_resources_{timestamp}"

    output_path = manager.export(format=format, filename=output)
    click.echo(f"\nResults exported to: {output_path}")


@cli.command()
@click.option(
    "--category",
    "-c",
    type=click.Choice([c.value for c in ResourceCategory]),
    help="Filter by category",
)
@click.option(
    "--free-only",
    is_flag=True,
    help="Show only free resources",
)
@click.option(
    "--search",
    "-q",
    default=None,
    help="Search query",
)
@click.option(
    "--format",
    "-f",
    type=click.Choice(["json", "csv", "excel"]),
    default="json",
    help="Export format",
)
@click.option(
    "--output",
    "-o",
    default=None,
    help="Output filename (without extension)",
)
def filter(category, free_only, search, format, output):
    """Filter and export specific resources."""
    click.echo("Running scrapers to gather resources...")

    manager = ScraperManager()
    manager.run_all_scrapers()

    resources = manager.resources

    # Apply filters
    if category:
        cat = ResourceCategory(category)
        resources = [r for r in resources if r.category == cat]
        click.echo(f"Filtered to category '{category}': {len(resources)} resources")

    if free_only:
        resources = [r for r in resources if r.is_free is True]
        click.echo(f"Filtered to free resources: {len(resources)} resources")

    if search:
        query_lower = search.lower()
        resources = [
            r for r in resources
            if query_lower in f"{r.title} {r.description or ''}".lower()
        ]
        click.echo(f"Search results for '{search}': {len(resources)} resources")

    if not resources:
        click.echo("No resources match the specified filters.")
        return

    # Export
    if output is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output = f"filtered_resources_{timestamp}"

    output_path = manager.export(format=format, filename=output, resources=resources)
    click.echo(f"\nResults exported to: {output_path}")


@cli.command()
def list_sources():
    """List all available resource sources."""
    click.echo("Available Resource Sources:\n")

    click.echo("Mental Health Sources:")
    from src.scrapers.mental_health import MentalHealthScraper
    for name, info in MentalHealthScraper.SOURCES.items():
        click.echo(f"  - {name}: {info['url']}")

    click.echo("\nPhysical Health Sources:")
    from src.scrapers.physical_health import PhysicalHealthScraper
    for name, info in PhysicalHealthScraper.SOURCES.items():
        click.echo(f"  - {name}: {info['url']}")

    click.echo("\nSupport Groups Sources:")
    from src.scrapers.support_groups import SupportGroupsScraper
    for name, info in SupportGroupsScraper.SOURCES.items():
        click.echo(f"  - {name}: {info['url']}")


@cli.command()
def categories():
    """List all resource categories."""
    click.echo("Available Resource Categories:\n")
    for category in ResourceCategory:
        click.echo(f"  - {category.value}")


if __name__ == "__main__":
    cli()
