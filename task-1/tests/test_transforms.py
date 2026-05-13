"""Tests for the pure transform functions (chapter Task 5).

Write at least 4 tests:
  - test_remove_invalid_drops_empty_names
  - test_clean_fields_normalizes_names
  - test_calculate_revenue_adds_fields
  - test_no_mutation
"""
import pytest
import copy

from src.transforms import (
    calculate_revenue,
    clean_fields,
    filter_zero_quantity,
    remove_invalid,
)


def test_remove_invalid_drops_empty_names():
    # TODO: feed in 3 rows (one valid, one empty product_name, one
    # whitespace-only product_name); assert only the valid one survives.
    data = [
        {"product_name": "Laptop", "price": 999.99},
        {"product_name": "", "price": 50.0},
        {"product_name": "  ", "price": 25.0},
    ]

    result = remove_invalid(data)

    assert len(result) == 1
    assert result[0]["product_name"] == "Laptop"


def test_clean_fields_normalizes_names():
    # TODO: feed a row with messy product_name and uppercase email; assert
    # the output has stripped + title-cased name and lowercase email.
     data = [
        {"product_name": "  laptop  ", "customer_email": "TEST@EMAIL.COM", "category": ""},
    ]

     result = clean_fields(data)

     assert result[0]["product_name"] == "Laptop"
     assert result[0]["customer_email"] == "test@email.com"
     assert result[0]["category"] == "Unknown"


def test_calculate_revenue_adds_fields():
    # TODO: feed a row with price=100, quantity=3; assert output has
    # revenue=300.0 and vat=63.0 (default VAT rate is 0.21).
    data = [{"price": 100.0, "quantity": 3},]

    result = calculate_revenue(data, vat_rate=0.21)

    assert result[0]["revenue"] == 300.0
    assert result[0]["vat"] == 63.0 #300 * 0.21
    


def test_no_mutation():
    # TODO: feed in a list, run any transform on it, assert the original
    # list is unchanged. This is the most important test in the file.
    data = [ {"product_name": "Laptop", "price": 100.0, "quantity": 1}, ]
    
    original = copy.deepcopy(data)

    _ = clean_fields(data)

    assert data == original
