# Add terminal-based one line product adding with a ruler.
# Add a feature to find a product by user-given name and brand name. (rather than a link)

import requests as req
from bs4 import BeautifulSoup as bs
import re
import csv
import time
from mail import send_email # Setup Mailing when necessary and add to Actions tab at last.

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
}

def check_product(url, discount):
    time.sleep(2) # Delay to avoid being blocked by the website for too many requests (and respect the website's terms of service!)
    if discount == 0:
        discount = None
    # Will be expanded to a list
    item_url = url  # Example product URL

    website = re.findall("https://(.*?)/", item_url)[0]
    # Define a trendyol, amazon, temu... functions for varying websites (see line 29)
    site = req.get(item_url, headers=headers)
    soup = bs(site.text, "html.parser")

    product_name = soup.find("h1", class_="product-title variant-pdp") 
    product_name = product_name.text.strip() if product_name else "Product name not found"

    # Will add multiple shop scripts but for now it only supports Trendyol links.
    # Things are repetitive and can be optimized but for now it works.
    price = soup.find("div", class_="discounted-price") if soup.find("div", class_="discounted-price") else None
    og_price = soup.find("div", class_="selling-price")  if soup.find("div", class_="selling-price") else None # Original price if not discounted
    if price is None and og_price is not None:
        return
    if price is None and og_price is None:
        try:
            og_price = soup.find("span", class_="discounted") # Naming is wrong but this is the original price if not discounted
            price = og_price
        except:
            exit("Product not found or the product is not available for sale.")
    price = price.text.strip() if price else "Price not found"
    og_price = og_price.text.strip() if og_price else "Price not found"
    price = re.sub(r"[^\d,]", "", price)
    og_price = re.sub(r"[^\d,]", "", og_price)
    price, og_price = price.replace(",", "."), og_price.replace(",", ".")
    if discount == 0:
        print(f"\nThis product {YELLOW}[{product_name}]{RESET} has a discount and is priced as:\n{GREEN}{price} ₼{RESET}")
    if discount != 0:
        discount_percentage = (float(og_price)-float(price))/float(og_price) * 100 
        if discount_percentage >= float(discount) and price != og_price: # type: ignore because if discount is None we won't reach this point
            print(f"\nThis product {YELLOW}[{product_name}]{RESET} has a discount of {GREEN}{discount_percentage:.2f}%{RESET} and is priced as:\n{GREEN}{price} ₼{RESET}")

with open("products.csv", "r", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        check_product(row["url"], row["discount"])

        