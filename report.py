"""Generate a price report from scraped book data in books.json."""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


DEFAULT_DATA_FILE = Path(__file__).resolve().parent / "books.json"


def load_books(path: Path = DEFAULT_DATA_FILE) -> list[dict[str, Any]]:
    """Load and return the list of book records from a JSON file."""
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("books.json must contain a JSON list of book objects.")
    return data


def average_price(books: list[dict[str, Any]]) -> float:
    """Return the mean price in pounds for a list of books, or 0.0 if empty."""
    if not books:
        return 0.0
    return sum(float(book["price"]) for book in books) / len(books)


def cheapest_book(books: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the book with the lowest price, or None if the list is empty."""
    if not books:
        return None
    return min(books, key=lambda book: float(book["price"]))


def count_five_star(books: list[dict[str, Any]]) -> int:
    """Return how many books have a 5-star rating."""
    return sum(1 for book in books if int(book["rating"]) == 5)


def category_summary(books: list[dict[str, Any]]) -> dict[str, dict[str, float | int]]:
    """Return book count and average price grouped by category."""
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for book in books:
        grouped[str(book["category"])].append(book)

    summary: dict[str, dict[str, float | int]] = {}
    for category, items in grouped.items():
        summary[category] = {
            "count": len(items),
            "average_price": average_price(items),
        }
    return summary


def format_report(books: list[dict[str, Any]]) -> str:
    """Format the book price report as human-readable text."""
    lines = [
        "Book Price Report",
        "=================",
        f"Total books: {len(books)}",
        f"Average price: £{average_price(books):.2f}",
    ]

    cheapest = cheapest_book(books)
    if cheapest is not None:
        lines.append(
            f"Cheapest book: {cheapest['title']} (£{float(cheapest['price']):.2f})"
        )
    else:
        lines.append("Cheapest book: N/A")

    lines.append(f"5-star books: {count_five_star(books)}")
    lines.append("")
    lines.append("By Category:")
    for category, stats in category_summary(books).items():
        lines.append(
            f"  - {category}: {stats['count']} books, avg £{stats['average_price']:.2f}"
        )

    return "\n".join(lines)


def main(data_path: Path = DEFAULT_DATA_FILE) -> int:
    """Run the CLI report and handle missing data files gracefully."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        books = load_books(data_path)
    except FileNotFoundError:
        print(
            f"Error: '{data_path.name}' was not found in '{data_path.parent}'.\n"
            "To generate it, use Firecrawl (see README.md) to scrape Travel, Mystery, "
            "and Science from books.toscrape.com into books.json, then run this report again."
        )
        return 1
    except (json.JSONDecodeError, ValueError) as exc:
        print(f"Error: '{data_path.name}' is not valid book data ({exc}).")
        return 1

    print(format_report(books))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
