import requests
from bs4 import BeautifulSoup
import logging

# Configure logging (So we see errors clearly)
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class JumiaScraper:
    """
    A blueprint for a tool that can fetch prices from Jumia.
    """

    def __init__(self):
        """
        The Constructor.
        This runs automatically when you create a new instance of the class.
        We use it to set up things we need for EVERY request (like headers).
        """
        # 'self' refers to the specific object we are creating.
        # We store the headers in 'self' so all other methods can use them.
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def fetch_price(self, url: str) -> dict:
        """
        The main public method. You give it a URL, it gives you the data.
        Returns a dictionary: {"item": str, "price": int}
        """
        try:
            logging.info(f"Connecting to {url}...")
            response = requests.get(url, headers=self.headers)

            if response.status_code != 200:
                logging.error(f"Failed to fetch page. Status: {response.status_code}")
                return None

            # Parse the HTML
            soup = BeautifulSoup(response.content, "html.parser")

            # 1. Get Name
            name_tag = soup.find("h1")
            product_name = name_tag.text.strip() if name_tag else "Unknown Product"

            # 2. Get Price
            # Note: We use the class name you found yesterday
            price_tag = soup.find("span", class_="-b -ubpt -tal -fs24 -prxs")

            if price_tag:
                raw_price = price_tag.text.strip()
                # We call our internal helper method to clean the number
                clean_price = self._clean_price(raw_price)
                
                logging.info(f"Successfully scraped: {product_name} -> ₦{clean_price}")
                
                return {
                    "item": product_name,
                    "price": clean_price,
                    "source": "Jumia"
                }
            else:
                logging.warning("Price tag not found on page.")
                return None

        except Exception as e:
            logging.error(f"Error occurred: {e}")
            return None

    def _clean_price(self, raw_price: str) -> int:
        """
        A 'Private' Helper Method.
        It starts with an underscore (_) to tell other developers:
        'Don't call this directly. It's for internal use only.'
        """
        # Remove "₦", ",", and spaces
        clean_str = raw_price.replace("₦", "").replace(",", "").strip()
        # Convert to integer
        return int(clean_str)