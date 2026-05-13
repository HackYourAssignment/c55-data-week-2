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
        {"product_name": "   ", "price": 25.0},
    ]
    result = remove_invalid(data)

    assert len(result) == 1
    assert result[0]["product_name"] == "Laptop"
    assert result[0]["price"] == 999.99
def test_clean_fields_normalizes_names():
    data = [
    {
        "product_name": "  laptop stand ",
        "customer_email": "ZEUS@OLYMPUS.ORG",
        "category": ""}

    ]
    result = clean_fields(data)
    assert result[0]["product_name"] == "Laptop Stand"
    assert result[0]["customer_email"] == "zeus@olympus.org"
    assert result[0]["category"] == "Unknown"
def test_calculate_revenue_adds_fields():
    data =[
        {
            "product_name": "Laptop",
            "price": "1000",
            "quantity": "2"
        }
    ]
    result = calculate_revenue(data)
    assert result[0]["revenue"] == 2000.0
    assert result[0]["vat"] == 420.0

def test_no_mutation():
    data = [
        {
            "product_name": "  laptop  ",
            "customer_email":" ZEUS@Test.coM",
            "category": "",}
    ]

    original_data = [row.copy() for row in data]
    clean_fields(data)
    assert data == original_data
