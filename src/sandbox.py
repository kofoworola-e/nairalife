from src.ingestion import JumiaScraper

def main():
    # 1. Instantiate the Class (Create the Object)
    scraper = JumiaScraper()

    # 2. Define the URL
    url = "https://www.jumia.com.ng/big-bull-rice-50kg-399018372.html" # Use your URL

    # 3. Use the Method
    # Notice how clean this looks compared to the script yesterday!
    data = scraper.fetch_price(url)

    # 4. Show Result
    if data:
        print("\n🎉 SUCCESS! Data Ready for Database:")
        print(data)
    else:
        print("\n❌ Failed to get data.")

if __name__ == "__main__":
    main()