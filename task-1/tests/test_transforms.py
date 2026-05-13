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
    filter_zero_quantity,
    remove_invalid,
)


def test_remove_invalid_drops_empty_names():
    data = [
        {"product_name": "Laptop", "price": 999.99},
        {"product_name": "", "price": 50.0},
        {"product_name": "  ", "price": 25.0},
    ]
    result = remove_invalid(data)
    assert len(result) == 1
    assert result[0]["product_name"] == "Laptop"


def test_clean_fields_normalizes_names():
    data = [
        {"product_name": "  laptop "},
        {"product_name": "PHONE"},
        {"product_name": "  "},
    ]
    assert clean_fields(data)[0]["product_name"] == "Laptop"
    assert clean_fields(data)[1]["product_name"] == "Phone"
    assert clean_fields(data)[2]["product_name"] == ""


def test_calculate_revenue_adds_fields():
    data = [
        {"product_name": "Laptop", "price": 999.99, "quantity": 3},
    ]
    result = calculate_revenue(data)
    assert len(result) == 1
    assert result[0]["revenue"] == 2999.97
    assert result[0]["vat"] == 629.99


def test_no_mutation():
    data = [
        {"product_name": "Laptop", "price": 999.99, "quantity": 3},
    ]
    original = data.copy()
    remove_invalid(data)
    clean_fields(data)
    calculate_revenue(data)
    filter_zero_quantity(data)
    assert data == original
