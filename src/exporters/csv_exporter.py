"""CSV exporter for wellness resources."""

import csv
from pathlib import Path

from src.models import WellnessResource
from src.exporters.base import BaseExporter


class CSVExporter(BaseExporter):
    """Export resources to CSV format."""

    @property
    def file_extension(self) -> str:
        return "csv"

    def export(
        self,
        resources: list[WellnessResource],
        filename: str,
    ) -> Path:
        """
        Export resources to a CSV file.

        Args:
            resources: List of resources to export
            filename: Name of the output file (without extension)

        Returns:
            Path to the exported file
        """
        output_path = self.get_output_path(filename)

        if not resources:
            # Create empty file with headers
            fieldnames = [
                "title", "url", "description", "category", "source",
                "organization", "phone", "email", "location", "is_free",
                "tags", "scraped_at"
            ]
        else:
            fieldnames = list(resources[0].to_dict().keys())

        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for resource in resources:
                row = resource.to_dict()
                # Convert tags list to comma-separated string
                if isinstance(row.get("tags"), list):
                    row["tags"] = ", ".join(row["tags"])
                writer.writerow(row)

        return output_path
