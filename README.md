# Amazon Theme Items Generator

An application that generates CSV files containing Amazon items matching a given theme, including product names, links, and prices.

## Features

- Search for Amazon products by theme
- Generate CSV files with product information
- Support for Amazon Product Advertising API
- Demo mode with sample data (no API credentials required)
- Customizable output options

## Quick Start

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd sku-selector
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Configure Amazon API credentials:
```bash
cp .env.example .env
# Edit .env and add your Amazon Product Advertising API credentials
```

### Basic Usage

Run the application with a theme:

```bash
python main.py camping
```

This will:
1. Search for items related to "camping"
2. Generate a CSV file in the `output/` directory
3. Display a preview of the results

## Usage Examples

### Simple search
```bash
python main.py fitness
```

### Specify maximum items
```bash
python main.py "kitchen gadgets" --max-items 15
```

### Custom output filename
```bash
python main.py cooking --output my_cooking_items.csv
```

### Custom output directory
```bash
python main.py "home decor" --output-dir ./results
```

### All options combined
```bash
python main.py "outdoor gear" --max-items 25 --output gear.csv --output-dir ./my_lists
```

## Command Line Options

```
positional arguments:
  theme                 The theme to search for (e.g., camping, fitness, cooking)

optional arguments:
  -h, --help           Show help message and exit
  --max-items N        Maximum number of items to fetch (default: 20)
  --output, -o FILE    Output filename (default: auto-generated)
  --output-dir DIR     Output directory (default: output)
```

## Output Format

The generated CSV file contains the following columns:

- **name**: Product name/title
- **link**: Amazon product URL
- **price**: Product price (formatted with currency)
- **asin**: Amazon Standard Identification Number

Example CSV output:
```csv
name,link,price,asin
Camping Tent 4 Person Waterproof,https://www.amazon.com/dp/B08XYZ1234,$89.99,B08XYZ1234
Portable Camping Stove with Fuel,https://www.amazon.com/dp/B08ABC5678,$34.99,B08ABC5678
```

## Amazon Product Advertising API Setup

To use real Amazon data instead of demo mode:

1. **Sign up for Amazon Associates Program**:
   - Visit: https://affiliate-program.amazon.com/
   - Create an account and complete the registration

2. **Get API Credentials**:
   - Go to: https://affiliate-program.amazon.com/assoc_credentials/home
   - Generate your Access Key, Secret Key, and Partner Tag

3. **Configure credentials**:
   ```bash
   cp .env.example .env
   ```

4. **Edit `.env` file**:
   ```env
   AMAZON_ACCESS_KEY=your_access_key_here
   AMAZON_SECRET_KEY=your_secret_key_here
   AMAZON_PARTNER_TAG=your_partner_tag_here
   AMAZON_COUNTRY=US
   ```

5. **Run the application**:
   ```bash
   python main.py camping
   ```

## Demo Mode

If Amazon API credentials are not configured, the application runs in demo mode with sample data. This is perfect for:

- Testing the application
- Understanding the output format
- Development and debugging

Demo mode generates realistic sample data based on the theme you provide.

## Configuration

Edit `config.py` to customize:

- `OUTPUT_DIR`: Default output directory (default: "output")
- `MAX_ITEMS`: Default maximum items per search (default: 20)
- `AMAZON_COUNTRY`: Amazon marketplace country code (default: "US")

Available country codes: US, UK, DE, FR, JP, CA, CN, IT, ES, IN, BR, MX, AU

## Project Structure

```
sku-selector/
├── main.py              # Main application entry point
├── amazon_search.py     # Amazon product search functionality
├── csv_generator.py     # CSV file generation
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variables
├── .gitignore          # Git ignore rules
├── README.md           # This file
└── output/             # Generated CSV files (created automatically)
```

## Dependencies

- **python-amazon-paapi**: Amazon Product Advertising API client
- **python-dotenv**: Environment variable management
- **requests**: HTTP library
- **beautifulsoup4**: HTML parsing (for potential web scraping features)
- **lxml**: XML/HTML processing

## Troubleshooting

### "Running in DEMO MODE"

This means API credentials are not configured. To use real Amazon data:
1. Check that `.env` file exists
2. Verify credentials are correct
3. Ensure all three credentials are set (ACCESS_KEY, SECRET_KEY, PARTNER_TAG)

### "Error searching Amazon API"

Possible causes:
- Invalid API credentials
- API rate limits exceeded
- Network connectivity issues
- Invalid country code

The application will automatically fall back to demo mode if API errors occur.

### Import errors

Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.7 or higher
- Internet connection (for API access)
- Amazon Product Advertising API credentials (optional, for real data)

## License

This project is provided as-is for educational and personal use.

## Notes

- Amazon's Product Advertising API has usage limits and terms of service
- Always comply with Amazon's API usage policies
- The demo mode is for testing purposes only
- Prices and availability are subject to change on Amazon

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
