"""Base exporter class."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional

from src.models import WellnessResource


class BaseExporter(ABC):
    """Base class for data exporters."""

    def __init__(self, output_dir: str = "data"):
        """
        Initialize the exporter.

        Args:
            output_dir: Directory to save exported files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    @property
    @abstractmethod
    def file_extension(self) -> str:
        """Return the file extension for this exporter."""
        pass

    @abstractmethod
    def export(
        self,
        resources: list[WellnessResource],
        filename: str,
    ) -> Path:
        """
        Export resources to a file.

        Args:
            resources: List of resources to export
            filename: Name of the output file (without extension)

        Returns:
            Path to the exported file
        """
        pass

    def get_output_path(self, filename: str) -> Path:
        """Get the full output path for a file."""
        return self.output_dir / f"{filename}.{self.file_extension}"
