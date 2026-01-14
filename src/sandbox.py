import requests
from bs4 import BeautifulSoup

# 1. The Target URL 
URL = "https://www.jumia.com.ng/big-bull-rice-50kg-399018372.html"

# 2. The Headers (The Disguise)
# If we don't send this, the website knows we are a bot and might block us.
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    print(f"📡 Connecting to {URL}...")
    response = requests.get(URL, headers=headers)
    
    # Check if connection was successful (Status Code 200)
    if response.status_code == 200:
        print("✅ Connection Successful!")
        
        # 3. Parse the HTML
        soup = BeautifulSoup(response.content, "html.parser")
        
        # 4. Extract Data 
        name_tag = soup.find("h1")
        product_name = name_tag.text.strip() if name_tag else "Unknown Product"

        price_tag = soup.find("span", class_="-b -ubpt -tal -fs24 -prxs")

        if price_tag:
            raw_price = price_tag.text.strip()

            # Clean the price string (remove currency symbols, commas, etc.)
            clean_price_str = raw_price.replace("₦", "").replace(",", "").strip()
        
            print("\n--- RESULTS ---")
            print(f"Item: {product_name}")
            print(f"Raw Price: {raw_price}")
            print(f"Clean Price (int): {clean_price_str}")
            print("----------------")

        else:
            print("❌ Price tag not found.")
        
    else:
        print(f"❌ Failed. Status Code: {response.status_code}")

except Exception as e:
    print(f"❌ Error: {e}")