# Add terminal-based one line product adding with a ruler.
# Add a feature to find a product by user-given name and brand name. (rather than a link)

import requests as req
from bs4 import BeautifulSoup as bs
import re
from initial import rules

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

rule, discount = rules()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
}

# Will be expanded to a list
item_url = "https://www.trendyol.com/ocean/vitamin-d3-600-iu-sprey-20-ml-p-2485389?boutiqueId=61&merchantId=1043305"  # Example product URL

site = req.get(item_url, headers=headers)
soup = bs(site.text, "html.parser")

product_name = soup.find("h1", class_="product-title variant-pdp") 
product_name = product_name.text.strip() if product_name else "Product name not found"

# Will add multiple shop scripts but for now it only supports Trendyol links.
# Things are repetitive and can be optimized but for now it works.
price = soup.find("div", class_="discounted-price") if soup.find("div", class_="discounted-price") else None
og_price = soup.find("div", class_="selling-price")  if soup.find("div", class_="selling-price") else None # Original price if not discounted
if price is None and og_price is not None:
    exit()
if price is None and og_price is None:
    exit("Product not found or the product is not available for sale.")
price = price.text.strip() if price else "Price not found"
og_price = og_price.text.strip() if og_price else "Price not found"
price = re.sub(r"[^\d,]", "", price)
og_price = re.sub(r"[^\d,]", "", og_price)
price, og_price = price.replace(",", "."), og_price.replace(",", ".")
if rule == 2:
    print(f"\nThis product {YELLOW}[{product_name}]{RESET} has a discount and is priced as:\n{GREEN}{price} ₼{RESET}")
if rule == 1:
    discount_percentage = (float(og_price)-float(price))/float(og_price) * 100 
    if discount_percentage >= float(discount): # type: ignore because if discount is None we won't reach this point
        print(f"\nThis product {YELLOW}[{product_name}]{RESET} has a discount of {GREEN}{discount_percentage:.2f}%{RESET} and is priced as:\n{GREEN}{price} ₼{RESET}")

