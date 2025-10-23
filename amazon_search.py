"""Amazon product search functionality."""
import random
from typing import List, Dict, Optional
import config

# Only import if credentials are available
if not config.DEMO_MODE:
    try:
        from amazon.paapi import AmazonAPI
    except ImportError:
        print("Warning: amazon-paapi not installed. Running in demo mode.")
        config.DEMO_MODE = True


class AmazonItemSearch:
    """Search for Amazon items based on themes."""

    def __init__(self):
        """Initialize the Amazon search client."""
        self.demo_mode = config.DEMO_MODE

        if not self.demo_mode:
            try:
                self.api = AmazonAPI(
                    access_key=config.AMAZON_ACCESS_KEY,
                    secret_key=config.AMAZON_SECRET_KEY,
                    partner_tag=config.AMAZON_PARTNER_TAG,
                    country=config.AMAZON_COUNTRY
                )
            except Exception as e:
                print(f"Warning: Could not initialize Amazon API: {e}")
                print("Falling back to demo mode.")
                self.demo_mode = True

    def search_by_theme(self, theme: str, max_items: int = None) -> List[Dict[str, str]]:
        """
        Search for Amazon items matching the given theme.

        Args:
            theme: The theme to search for (e.g., "camping", "fitness", "cooking")
            max_items: Maximum number of items to return (default from config)

        Returns:
            List of dictionaries containing item information:
            - name: Product name
            - link: Amazon product URL
            - price: Product price
            - asin: Amazon Standard Identification Number
        """
        if max_items is None:
            max_items = config.MAX_ITEMS

        if self.demo_mode:
            return self._generate_demo_data(theme, max_items)
        else:
            return self._search_real_api(theme, max_items)

    def _search_real_api(self, theme: str, max_items: int) -> List[Dict[str, str]]:
        """Search using the real Amazon Product Advertising API."""
        items = []

        try:
            # Search for products using the API
            search_result = self.api.search_items(
                keywords=theme,
                item_count=min(max_items, 10),  # API limit per request
                resources=[
                    'ItemInfo.Title',
                    'Offers.Listings.Price',
                    'DetailPageURL'
                ]
            )

            if search_result and hasattr(search_result, 'items'):
                for item in search_result.items:
                    item_data = {
                        'name': '',
                        'link': '',
                        'price': 'N/A',
                        'asin': item.asin if hasattr(item, 'asin') else ''
                    }

                    # Extract title
                    if hasattr(item, 'item_info') and hasattr(item.item_info, 'title'):
                        item_data['name'] = item.item_info.title.display_value

                    # Extract price
                    if hasattr(item, 'offers') and hasattr(item.offers, 'listings'):
                        if item.offers.listings:
                            listing = item.offers.listings[0]
                            if hasattr(listing, 'price'):
                                price_info = listing.price
                                if hasattr(price_info, 'display_amount'):
                                    item_data['price'] = price_info.display_amount

                    # Extract URL
                    if hasattr(item, 'detail_page_url'):
                        item_data['link'] = item.detail_page_url

                    items.append(item_data)

        except Exception as e:
            print(f"Error searching Amazon API: {e}")
            print("Generating demo data instead.")
            return self._generate_demo_data(theme, max_items)

        return items

    def _generate_demo_data(self, theme: str, max_items: int) -> List[Dict[str, str]]:
        """Generate demo data for testing when API is not available."""
        print(f"\n[DEMO MODE] Generating sample data for theme: '{theme}'")
        print("To use real Amazon data, configure API credentials in .env file\n")

        # Sample product templates based on common themes
        theme_products = {
            'camping': [
                'Camping Tent 4 Person Waterproof',
                'Portable Camping Stove with Fuel',
                'Sleeping Bag Cold Weather',
                'LED Camping Lantern Rechargeable',
                'Camping Cookware Set Backpacking',
                'Hiking Backpack 50L',
                'Camping Chair Folding Lightweight',
                'First Aid Kit Camping',
                'Water Filter Portable Camping',
                'Camping Hammock with Mosquito Net'
            ],
            'fitness': [
                'Adjustable Dumbbell Set 50lbs',
                'Yoga Mat Non-Slip Thick',
                'Resistance Bands Set of 5',
                'Foam Roller for Muscle Recovery',
                'Jump Rope Speed Training',
                'Fitness Tracker Heart Rate Monitor',
                'Workout Gloves Weight Lifting',
                'Exercise Ball 65cm',
                'Ankle Weights Adjustable',
                'Pull Up Bar Doorway'
            ],
            'cooking': [
                'Chef Knife 8 Inch Professional',
                'Non-Stick Cookware Set 12 Piece',
                'Cast Iron Skillet 12 Inch',
                'Instant Pot Pressure Cooker',
                'Cutting Board Set Bamboo',
                'Kitchen Utensil Set Stainless Steel',
                'Digital Food Scale',
                'Spice Rack Organizer 20 Jars',
                'Mixing Bowls Set of 6',
                'Measuring Cups and Spoons Set'
            ]
        }

        # Default generic products
        default_products = [
            f'{theme.title()} Essential Item',
            f'Premium {theme.title()} Kit',
            f'Professional {theme.title()} Set',
            f'{theme.title()} Starter Bundle',
            f'Deluxe {theme.title()} Package'
        ]

        # Select appropriate products based on theme
        theme_lower = theme.lower()
        products = default_products
        for key, prods in theme_products.items():
            if key in theme_lower or theme_lower in key:
                products = prods
                break

        # Generate items
        items = []
        for i in range(min(max_items, len(products))):
            price = round(random.uniform(15.99, 199.99), 2)
            asin = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=10))

            items.append({
                'name': products[i],
                'link': f'https://www.amazon.com/dp/{asin}',
                'price': f'${price:.2f}',
                'asin': asin
            })

        return items


def search_amazon_by_theme(theme: str, max_items: int = None) -> List[Dict[str, str]]:
    """
    Convenience function to search Amazon by theme.

    Args:
        theme: The theme to search for
        max_items: Maximum number of items to return

    Returns:
        List of item dictionaries
    """
    searcher = AmazonItemSearch()
    return searcher.search_by_theme(theme, max_items)
