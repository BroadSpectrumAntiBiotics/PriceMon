import requests as req
from bs4 import BeautifulSoup as bs
import re
from initial import rules

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

rule = rules()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
}

# Will be expanded to a list
item_url = "https://www.trendyol.com/ocean/vitamin-d3-600-iu-sprey-20-ml-p-2485389?boutiqueId=61&merchantId=1043305"  # Example product URL

site = req.get(item_url, headers=headers)
soup = bs(site.text, "html.parser")

product_name = soup.find("h1", class_="product-title variant-pdp").text.strip() if not None else "Product name not found"

# Will add multiple shop scripts but for now it only supports Trendyol links.
for price in soup.find_all("div", class_="discounted-price"):
    if rule == 2:
        price = price.text.strip()
        price = re.sub(r"[^\d,]", "", price)
        print(f"\nThis product {YELLOW}[{product_name}]{RESET} has a discount and is priced as:\n{GREEN}{price} ₼{RESET}")

