# Book Tracker

A price-tracking tool that turns competitor book pages from [books.toscrape.com](https://books.toscrape.com) into structured JSON (`books.json`) and generates a repeatable price report (`report.py`) without calling Firecrawl or an LLM at report time.

## Running the report

```bash
uv run python report.py
```

If `books.json` is missing, `report.py` prints a clear message explaining how to generate it and exits without a traceback.

## Running the tests

```bash
uv run pytest
```

## Collecting the data again

1. Set your Firecrawl API key in your environment (never save it inside this repository):
   - **PowerShell:** `$env:FIRECRAWL_API_KEY="fc-your-key-here"`
   - **bash/zsh:** `export FIRECRAWL_API_KEY="fc-your-key-here"`
2. Use Firecrawl to **map** `https://books.toscrape.com` first to confirm the category URLs.
3. **Scrape** all pages for **Travel**, **Mystery** (including `page-2.html`), and **Science** (`science_22`, not `science-fiction_16`) into `books.json` with keys `title`, `category`, `price`, `rating`, and `in_stock`.

## Data verification notes

- **Category counts checked against the site:**
  - Travel: 11 books (`travel_2/index.html`) — avg £39.79
  - Mystery: 32 books (`mystery_3/index.html` [20] + `mystery_3/page-2.html` [12]) — avg £31.72
  - Science: 14 books (`science_22/index.html`) — avg £33.09
  - Total: 57 books — avg £33.61, cheapest *The Origin of Species* (£10.01), 8 five-star books
- **Field-by-field spot checks (3 books per category):**
  - **Travel:** *It's Only the Himalayas* (£45.17, 2★, in stock), *Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond* (£49.43, 4★, in stock), *See America: A Celebration of Our National Parks & Treasured Sites* (£48.87, 3★, in stock)
  - **Mystery:** *Sharp Objects* (£47.82, 4★, in stock), *In a Dark, Dark Wood* (£19.63, 1★, in stock), *The Past Never Ends* (£56.50, 4★, in stock)
  - **Science:** *The Most Perfect Thing: Inside (and Outside) a Bird's Egg* (£42.96, 4★, in stock), *Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine* (£57.36, 5★, in stock), *Sorting the Beef from the Bull: The Science of Food Fraud Forensics* (£44.74, 4★, in stock)
- **Extraction checks & fixes:**
  - Included Mystery `page-2.html` so all 32 Mystery books are captured (not just the first 20).
  - Extracted full titles from the link `title` attribute instead of truncated visible text ending in `...`.
  - Parsed `star-rating <Word>` CSS classes into integer ratings `1`–`5`, and stored prices as numeric floats in pounds.
