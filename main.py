#!/usr/bin/env python3
"""
Amazon Theme Items Generator

Generate CSV files with Amazon items matching a given theme.
"""
import argparse
import sys
from amazon_search import search_amazon_by_theme
from csv_generator import create_csv_from_items
import config


def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(
        description='Generate a CSV file with Amazon items matching a theme',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py camping
  python main.py "fitness equipment" --max-items 15
  python main.py cooking --output cooking_items.csv
  python main.py "home decor" --max-items 25 --output-dir ./my_results

Note:
  If Amazon API credentials are not configured in .env file,
  the application will run in demo mode with sample data.
        """
    )

    parser.add_argument(
        'theme',
        type=str,
        help='The theme to search for (e.g., camping, fitness, cooking)'
    )

    parser.add_argument(
        '--max-items',
        type=int,
        default=config.MAX_ITEMS,
        help=f'Maximum number of items to fetch (default: {config.MAX_ITEMS})'
    )

    parser.add_argument(
        '--output',
        '-o',
        type=str,
        default=None,
        help='Output filename (default: auto-generated based on theme and timestamp)'
    )

    parser.add_argument(
        '--output-dir',
        type=str,
        default=config.OUTPUT_DIR,
        help=f'Output directory (default: {config.OUTPUT_DIR})'
    )

    args = parser.parse_args()

    try:
        # Display header
        print("=" * 60)
        print("Amazon Theme Items Generator")
        print("=" * 60)
        print(f"Theme: {args.theme}")
        print(f"Max items: {args.max_items}")
        print()

        # Search for items
        print(f"Searching for items related to '{args.theme}'...")
        items = search_amazon_by_theme(args.theme, args.max_items)

        if not items:
            print("No items found for this theme.")
            return 1

        print(f"Found {len(items)} items")
        print()

        # Display preview of items
        print("Preview of items:")
        print("-" * 60)
        for i, item in enumerate(items[:5], 1):
            print(f"{i}. {item['name']}")
            print(f"   Price: {item['price']}")
            print(f"   Link: {item['link']}")
            print()

        if len(items) > 5:
            print(f"... and {len(items) - 5} more items")
            print()

        # Generate CSV
        print("Generating CSV file...")
        csv_path = create_csv_from_items(
            items,
            args.theme,
            filename=args.output,
            output_dir=args.output_dir
        )

        print("=" * 60)
        print(f"Success! CSV file created at:")
        print(f"  {csv_path}")
        print("=" * 60)
        print()

        # Display CSV info
        print(f"Total items: {len(items)}")
        print(f"Columns: name, link, price, asin")
        print()

        if config.DEMO_MODE:
            print("NOTE: Running in DEMO MODE with sample data")
            print("To use real Amazon data:")
            print("  1. Copy .env.example to .env")
            print("  2. Add your Amazon Product Advertising API credentials")
            print("  3. Run the script again")
            print()

        return 0

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return 130

    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
