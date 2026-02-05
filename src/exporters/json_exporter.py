"""JSON exporter for wellness resources."""

import json
from pathlib import Path
from datetime import datetime

from src.models import WellnessResource
from src.exporters.base import BaseExporter


class JSONExporter(BaseExporter):
    """Export resources to JSON format."""

    @property
    def file_extension(self) -> str:
        return "json"

    def export(
        self,
        resources: list[WellnessResource],
        filename: str,
    ) -> Path:
        """
        Export resources to a JSON file.

        Args:
            resources: List of resources to export
            filename: Name of the output file (without extension)

        Returns:
            Path to the exported file
        """
        output_path = self.get_output_path(filename)

        data = {
            "metadata": {
                "exported_at": datetime.now().isoformat(),
                "total_resources": len(resources),
            },
            "resources": [resource.to_dict() for resource in resources],
        }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        return output_path
