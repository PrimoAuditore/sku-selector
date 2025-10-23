"""Configuration settings for the Amazon Theme Items Generator."""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Amazon Product Advertising API credentials
AMAZON_ACCESS_KEY = os.getenv('AMAZON_ACCESS_KEY', '')
AMAZON_SECRET_KEY = os.getenv('AMAZON_SECRET_KEY', '')
AMAZON_PARTNER_TAG = os.getenv('AMAZON_PARTNER_TAG', '')
AMAZON_COUNTRY = os.getenv('AMAZON_COUNTRY', 'US')

# Application settings
OUTPUT_DIR = 'output'
MAX_ITEMS = 20  # Maximum number of items to fetch per theme
DEFAULT_CURRENCY = 'USD'

# Demo mode (when API credentials are not available)
DEMO_MODE = not all([AMAZON_ACCESS_KEY, AMAZON_SECRET_KEY, AMAZON_PARTNER_TAG])
