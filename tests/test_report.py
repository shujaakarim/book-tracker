"""Unit tests for report.py using small synthetic book lists."""

from pathlib import Path

import pytest

from report import (
    average_price,
    category_summary,
    cheapest_book,
    count_five_star,
    main,
)


SAMPLE_BOOKS = [
    {
        "title": "Mountain Trails",
        "category": "Travel",
        "price": 20.00,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "Hidden Clues",
        "category": "Mystery",
        "price": 10.00,
        "rating": 3,
        "in_stock": True,
    },
    {
        "title": "Midnight Case",
        "category": "Mystery",
        "price": 30.00,
        "rating": 4,
        "in_stock": False,
    },
    {
        "title": "Quantum Notes",
        "category": "Science",
        "price": 40.00,
        "rating": 5,
        "in_stock": True,
    },
]


def test_average_price() -> None:
    """Average price computes the mean across all books."""
    assert average_price(SAMPLE_BOOKS) == pytest.approx(25.00)
    assert average_price([]) == 0.0


def test_cheapest_book() -> None:
    """Cheapest book returns the record with the lowest price."""
    cheapest = cheapest_book(SAMPLE_BOOKS)
    assert cheapest is not None
    assert cheapest["title"] == "Hidden Clues"
    assert cheapest["price"] == 10.00
    assert cheapest_book([]) is None


def test_count_five_star_including_none() -> None:
    """5-star counter handles lists with and without 5-star books."""
    assert count_five_star(SAMPLE_BOOKS) == 2

    no_five_star_books = [
        {"title": "Book A", "category": "Travel", "price": 15.0, "rating": 4, "in_stock": True},
        {"title": "Book B", "category": "Science", "price": 12.5, "rating": 2, "in_stock": True},
    ]
    assert count_five_star(no_five_star_books) == 0


def test_category_summary() -> None:
    """Category summary groups book counts and average prices accurately."""
    summary = category_summary(SAMPLE_BOOKS)
    assert summary["Travel"]["count"] == 1
    assert summary["Travel"]["average_price"] == pytest.approx(20.00)
    assert summary["Mystery"]["count"] == 2
    assert summary["Mystery"]["average_price"] == pytest.approx(20.00)
    assert summary["Science"]["count"] == 1
    assert summary["Science"]["average_price"] == pytest.approx(40.00)


def test_missing_file_returns_clean_message(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Running main on a missing books.json prints guidance and returns exit code 1."""
    missing_path = tmp_path / "books.json"
    exit_code = main(missing_path)
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "was not found" in captured.out
    assert "Traceback" not in captured.out
