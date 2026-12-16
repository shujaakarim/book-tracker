# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server and reports on prices.

## Common commands

- Run the report: `uv run python report.py`
- Run the tests: `uv run pytest`

## Rules

- Only scrape books.toscrape.com.
- Map before you scrape. Never crawl the whole site; ask me first.
- Prices are numbers in pounds, never strings.
- Never print, log or save the Firecrawl API key.

## Project structure

- `books.json`: Scraped book records for Travel, Mystery, and Science (`title`, `category`, `price`, `rating`, `in_stock`).
- `report.py`: Reads `books.json` and prints the price report (no Firecrawl or LLM calls).
- `tests/test_report.py`: Unit tests for the report calculation functions.
