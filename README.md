# PriceMon

PriceMon is a small Python command-line tool that checks product prices from URLs
listed in `products.csv`. It currently targets Trendyol product pages, reports
discounted prices, and compares each price with a requested minimum discount
percentage.

The project also contains a basic Gmail SMTP email helper for future notification
support. Email sending is not connected to the price-check loop yet.

## What it does

For every row in `products.csv`, `main.py`:

1. Reads the product URL and discount threshold.
2. Waits two seconds before requesting the next page.
3. Downloads the page HTML with a browser-like `User-Agent` header.
4. Extracts the product title, selling price, and original price from known
   Trendyol HTML elements.
5. Prints a result when the product has a discount.
6. When a threshold is set, prints the result only if the calculated discount is
   at least that percentage.

The calculated discount is:

```text
(original price - discounted price) / original price * 100
```

Prices are normalized from the page's comma-decimal format to a Python numeric
value before the comparison.

## Repository files

- `main.py` - reads `products.csv`, downloads product pages, and prints matches.
- `mail.py` - standalone Gmail SMTP helper for sending a fixed test email.
- `products.csv` - the watched product list.
- `.env.example` - names for the SMTP environment variables.
- `LICENSE` - MIT license.

## Requirements

- Python 3
- Internet access
- Python packages:
  - `requests`
  - `beautifulsoup4`
  - `python-dotenv`

Install the packages with:

```bash
python3 -m pip install requests beautifulsoup4 python-dotenv
```

There is currently no dependency or virtual-environment manifest, so installing
the packages explicitly is required.

## Running PriceMon

The CSV must use `url` and `discount` headers:

```csv
url,discount
https://www.trendyol.com/example-product-p-123,20
https://www.trendyol.com/another-product-p-456,0
```

`discount` is a percentage threshold. For example, `20` reports a matching
product only when its calculated discount is at least 20 percent. The threshold
must be a number.

Run the monitor from the repository root:

```bash
python3 main.py
```

The script prints matching products and their current prices to the terminal.
It exits after checking all rows once; it does not poll continuously.

## Email helper

`mail.py` can send a plain-text message through Gmail SMTP on port 465. Copy
`.env.example` to `.env` and replace the placeholders:

```dotenv
EMAIL_USER="youremail@gmail.com"
EMAIL_PASS="your-gmail-app-password"
```

Run the helper directly:

```bash
python3 mail.py
```

Use a Gmail app password rather than the account's normal password. Keep `.env`
out of source control; it is excluded by `.gitignore`.

## Current limitations

PriceMon is an early, narrowly scoped prototype:

- It only supports Trendyol HTML structures. Amazon, Temu, and other shops are
  mentioned as future possibilities but have no implementations.
- Product lookup by name or brand is not implemented. Products must be added as
  URLs.
- The HTML selectors are fragile and may stop working when a website changes
  its markup.
- The CSV is read once at startup. There is no CLI for adding or removing
  products.
- There is no continuous scheduler or background polling loop.
- There is no persistence of price history or change history.
- Notifications are not automated. `send_email()` is not called by `main.py`.
- The email helper is a fixed test message and has no SMTP recipient or
  configuration options.
- The script has minimal error handling and does not validate HTTP status,
  malformed CSV values, network failures, or unavailable products consistently.
- Request timing is fixed at two seconds and has no retry or rate-limit handling.
- A checkout or purchase flow is not included.
- The project has no automated tests or linter configuration.

The zero-threshold behavior should be treated as a limitation rather than a
stable API: CSV values are strings, and the implementation compares them with
numeric zero in some parts of its logic. Discount detection also depends on
which Trendyol price elements are present.

## Expected future direction

The comments and structure indicate the intended project evolution:

- Add product entries interactively from the terminal.
- Find products from a name and brand instead of requiring a direct URL.
- Add separate site-specific parsers and a reusable product interface.
- Reduce repeated parsing logic and improve fallback selector handling.
- Integrate email notifications with `main.py`, with configurable recipients,
  subject, and message content.
- Support scheduling, for example through a cron job or GitHub Actions.
- Add validation and clear terminal errors for network, HTTP, CSV, and
  unavailable-product cases.
- Persist results or price history and expose multiple notification channels.
- Add tests for CSV parsing and site-specific price extraction.

## What this project is not

- It is not a universal price-comparison or e-commerce service.
- It is not a real-time inventory or stock tracker.
- It does not guarantee correct extraction when a retailer changes or blocks
  scraping.
- It does not bypass anti-bot measures or retailer terms of service.
- It does not place orders or provide purchase automation.
- It is not production-ready for personal credentials or large-scale monitoring.

Web scraping may be subject to a website's terms of service and robots policy.
Use this tool only for pages and data you are permitted to access.

## License

MIT. See [LICENSE](LICENSE).
