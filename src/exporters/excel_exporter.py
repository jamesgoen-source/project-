"""Excel exporter for wellness resources."""

from pathlib import Path

import pandas as pd

from src.models import WellnessResource
from src.exporters.base import BaseExporter


class ExcelExporter(BaseExporter):
    """Export resources to Excel format."""

    @property
    def file_extension(self) -> str:
        return "xlsx"

    def export(
        self,
        resources: list[WellnessResource],
        filename: str,
    ) -> Path:
        """
        Export resources to an Excel file.

        Args:
            resources: List of resources to export
            filename: Name of the output file (without extension)

        Returns:
            Path to the exported file
        """
        output_path = self.get_output_path(filename)

        # Convert resources to list of dictionaries
        data = []
        for resource in resources:
            row = resource.to_dict()
            # Convert tags list to comma-separated string
            if isinstance(row.get("tags"), list):
                row["tags"] = ", ".join(row["tags"])
            data.append(row)

        # Create DataFrame and export to Excel
        df = pd.DataFrame(data)

        # Reorder columns for better readability
        column_order = [
            "title", "category", "description", "url", "source",
            "organization", "phone", "email", "location", "is_free",
            "tags", "scraped_at"
        ]
        # Only include columns that exist
        columns = [col for col in column_order if col in df.columns]
        df = df[columns]

        # Export to Excel with formatting
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name="Resources", index=False)

            # Auto-adjust column widths
            worksheet = writer.sheets["Resources"]
            for idx, col in enumerate(df.columns):
                max_length = max(
                    df[col].astype(str).map(len).max(),
                    len(col)
                )
                # Cap width at 50 characters
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[chr(65 + idx)].width = adjusted_width

        return output_path
