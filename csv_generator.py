"""CSV generation functionality for Amazon items."""
import csv
import os
from datetime import datetime
from typing import List, Dict
import config


class CSVGenerator:
    """Generate CSV files from Amazon item data."""

    def __init__(self, output_dir: str = None):
        """
        Initialize the CSV generator.

        Args:
            output_dir: Directory to save CSV files (default from config)
        """
        self.output_dir = output_dir or config.OUTPUT_DIR
        self._ensure_output_dir()

    def _ensure_output_dir(self):
        """Create output directory if it doesn't exist."""
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_csv(
        self,
        items: List[Dict[str, str]],
        theme: str,
        filename: str = None
    ) -> str:
        """
        Generate a CSV file from Amazon items.

        Args:
            items: List of item dictionaries (name, link, price, asin)
            theme: The theme that was searched
            filename: Custom filename (optional, will auto-generate if not provided)

        Returns:
            Path to the generated CSV file
        """
        if not items:
            raise ValueError("No items to write to CSV")

        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_theme = "".join(c if c.isalnum() else "_" for c in theme)
            filename = f"{safe_theme}_{timestamp}.csv"

        # Ensure .csv extension
        if not filename.endswith('.csv'):
            filename += '.csv'

        filepath = os.path.join(self.output_dir, filename)

        # Write CSV file
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            # Define columns
            fieldnames = ['name', 'link', 'price', 'asin']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            # Write header
            writer.writeheader()

            # Write items
            for item in items:
                writer.writerow({
                    'name': item.get('name', ''),
                    'link': item.get('link', ''),
                    'price': item.get('price', 'N/A'),
                    'asin': item.get('asin', '')
                })

        return filepath

    def generate_csv_simple(
        self,
        items: List[Dict[str, str]],
        theme: str,
        filename: str = None,
        include_asin: bool = False
    ) -> str:
        """
        Generate a simple CSV file with just name, link, and price.

        Args:
            items: List of item dictionaries
            theme: The theme that was searched
            filename: Custom filename (optional)
            include_asin: Whether to include ASIN column

        Returns:
            Path to the generated CSV file
        """
        if not items:
            raise ValueError("No items to write to CSV")

        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_theme = "".join(c if c.isalnum() else "_" for c in theme)
            filename = f"{safe_theme}_{timestamp}.csv"

        # Ensure .csv extension
        if not filename.endswith('.csv'):
            filename += '.csv'

        filepath = os.path.join(self.output_dir, filename)

        # Write CSV file
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            # Define columns based on include_asin
            if include_asin:
                fieldnames = ['name', 'link', 'price', 'asin']
            else:
                fieldnames = ['name', 'link', 'price']

            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            # Write header
            writer.writeheader()

            # Write items
            for item in items:
                row_data = {
                    'name': item.get('name', ''),
                    'link': item.get('link', ''),
                    'price': item.get('price', 'N/A')
                }
                if include_asin:
                    row_data['asin'] = item.get('asin', '')

                writer.writerow(row_data)

        return filepath


def create_csv_from_items(
    items: List[Dict[str, str]],
    theme: str,
    filename: str = None,
    output_dir: str = None
) -> str:
    """
    Convenience function to create a CSV from items.

    Args:
        items: List of item dictionaries
        theme: The theme that was searched
        filename: Custom filename (optional)
        output_dir: Output directory (optional)

    Returns:
        Path to the generated CSV file
    """
    generator = CSVGenerator(output_dir)
    return generator.generate_csv(items, theme, filename)
