"""Tests for the pure transform functions (chapter Task 5).

Write at least 4 tests:
  - test_remove_invalid_drops_empty_names
  - test_clean_fields_normalizes_names
  - test_calculate_revenue_adds_fields
  - test_no_mutation
"""
import pytest

from src.transforms import (
    calculate_revenue,
    clean_fields,
    remove_invalid,
)


def test_remove_invalid_drops_empty_names():
    rows = [
        {"product_name": "Laptop", "price": 100.0},
        {"product_name": "", "price": 50.0},
        {"product_name": "   ", "price": 25.0},
    ]

    result = remove_invalid(rows)

    assert len(result) == 1
    assert result[0]["product_name"] == "Laptop"

@pytest.mark.parametrize(
    "raw_name, raw_email, expected_name, expected_email",
    [
        ("  laptop stand  ", "  USER@EXAMPLE.COM  ", "Laptop Stand", "user@example.com"),
        ("MOUSE", "CUSTOMER@MAIL.COM", "Mouse", "customer@mail.com"),
    ],
)

def test_clean_fields_normalizes_names(
    raw_name: str,
    raw_email: str,
    expected_name: str,
    expected_email: str,
):
    rows = [
        {
            "product_name": raw_name,
            "customer_email": raw_email,
            "category": "accessories",
        }
    ]

    result = clean_fields(rows)

    assert result[0]["product_name"] == expected_name
    assert result[0]["customer_email"] == expected_email


def test_calculate_revenue_adds_fields():
    rows = [
        {
            "product_name": "Laptop",
            "price": 100,
            "quantity": 3,
        }
    ]

    result = calculate_revenue(rows)

    assert result[0]["revenue"] == 300.0
    assert result[0]["vat"] == 63.0


def test_no_mutation():
    rows = [
        {
            "product_name": "  laptop stand  ",
            "customer_email": "  USER@EXAMPLE.COM  ",
            "category": "accessories",
        }
    ]

    original = [
        {
            "product_name": "  laptop stand  ",
            "customer_email": "  USER@EXAMPLE.COM  ",
            "category": "accessories",
        }
    ]

    clean_fields(rows)

    assert rows == original
