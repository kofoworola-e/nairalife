import logging
from src.ingestion import JumiaScraper
from src.database import init_db, save_price

# Configure logging for the main application flow
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

def run_pipeline():
    """
    The Master Function.
    It coordinates the scraping and saving process for all items.
    """
    logging.info("Starting NairaLife Data Pipeline...")
    
    # 1. Initialize Database
    init_db()

    # 2. Define our "Shopping List"
    # In the future, we can move this to a config file.
    items_to_track = [
        {
            "name": "Rice (5kg)",
            "url": "https://www.jumia.com.ng/big-bull-rice-5kg-399018373.html"
        },
        {
            "name": "Vegetable Oil (750ml)",
            "url": "https://www.jumia.com.ng/golden-penny-soya-oil-750ml-401725306.html" 
        },
        {
            "name": "Malt Drink (24x330ml)",
            "url": "https://www.jumia.com.ng/malta-guinness-can-330ml-x24-404812184.html"
        },
        {
            "name": "Milo Activ-Go (800g)",
            "url": "https://www.jumia.com.ng/milo-activ-go-sachet-800g-87161787.html"
        }
    ]

    scraper = JumiaScraper()

    # 3. Loop through the list
    for item in items_to_track:
        logging.info(f"Processing: {item['name']}")
        
        data = scraper.fetch_price(item['url'])

        if data:
            save_price(data['item'], data['price'], data['source'])
            logging.info(f"Success for {item['name']}")
        else:
            logging.error(f"Failed to get data for {item['name']}")

    logging.info("Pipeline finished.")
if __name__ == "__main__":
    run_pipeline()