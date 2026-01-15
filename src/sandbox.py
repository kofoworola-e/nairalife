from src.ingestion import JumiaScraper
from src.database import init_db, save_price

def main():
    # Initialize the database (create tables if needed)
    init_db()

    # Instantiate the Class (scrape)
    scraper = JumiaScraper()
    url = "https://www.jumia.com.ng/big-bull-rice-50kg-399018372.html" 

    data = scraper.fetch_price(url)

    # Save
    if data:
        print("\n💾 Saving to Database:")
        save_price(
            item=data["item"], 
            price=data["price"], 
            source=data["source"]
            )
        print("✅ Data saved!")
    else:
        print("\n❌ Failed to get data, nothing to save.")

if __name__ == "__main__":
    main()