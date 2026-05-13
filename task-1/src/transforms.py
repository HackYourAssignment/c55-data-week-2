"""Pure transform functions over a list of dicts.

Tasks (see chapter Task 3):
  Build at least these four pure, composable transforms. Each MUST:
    - take a list of dicts and return a NEW list (never mutate the input)
    - be free of I/O (no file reads, no prints)
    - be testable with hand-rolled data (see tests/test_transforms.py)

Each function must return a new list of new dicts, not mutate the input
rows in place. The chapter (Functional Composition) shows the canonical
pattern; the auto-grader checks that you used it inside the function
bodies, not just in prose.
"""


def remove_invalid(rows: list[dict]) -> list[dict]:
    """Remove rows with empty product_name OR negative price.


    Empty here means missing, "", or whitespace-only.
    """
    clean_rows = []
    for row in rows:
        product_name = row.get("product_name", "")
        price = row.get("price", 0)

        if not product_name.strip():
            continue  # Skip rows with empty product_name

        try:
            price_value = float(price)
            if price_value < 0:
                continue  # Skip rows with negative price
        except (ValueError, TypeError):
            continue  # Skip rows where price is not a valid number

        clean_rows.append(row.copy())  # Keep valid rows

    return clean_rows


def clean_fields(rows: list[dict]) -> list[dict]:
    """Clean string fields:

    - product_name: strip + title-case
    - customer_email: strip + lowercase
    - category: default to "Unknown" if missing or empty

    Return a new list. Do not mutate the input rows.
    """
    clean_rows = []
    for row in rows:
        clean_row = row.copy()  # Create a copy to avoid mutating the input

        # Clean product_name
        product_name = clean_row.get("product_name", "")
        clean_row["product_name"] = product_name.strip().title()

        # Clean customer_email
        customer_email = clean_row.get("customer_email", "")
        clean_row["customer_email"] = customer_email.strip().lower()

        # Clean category
        category = clean_row.get("category", "")
        clean_row["category"] = category.strip().title() if category.strip() else "Unknown"

        clean_rows.append(clean_row)
    return clean_rows

def calculate_revenue(rows: list[dict], vat_rate: float = 0.21) -> list[dict]:
    """Add 'revenue' (price * quantity) and 'vat' (revenue * vat_rate) fields.

    Round both to 2 decimal places. Coerce price/quantity from string if needed.
    """
    clean_rows = []
    for row in rows:
        clean_row = row.copy()  # Create a copy to avoid mutating the input

        try:
            price = float(clean_row.get("price", 0))
            quantity = int(clean_row.get("quantity", 0))
            revenue = round(price * quantity, 2)
            vat = round(revenue * vat_rate, 2)
            clean_row["price"] = price 
            clean_row["quantity"] = quantity
            clean_row["revenue"] = revenue
            clean_row["vat"] = vat
        except (ValueError, TypeError):
            clean_row["price"] = 0.0
            clean_row["quantity"] = 0  
            clean_row["revenue"] = 0.0
            clean_row["vat"] = 0.0

        clean_rows.append(clean_row)
    return clean_rows


def filter_zero_quantity(rows: list[dict]) -> list[dict]:
    """Remove rows where quantity is 0."""
    clean_rows = []
    for row in rows:
        try:
            quantity = int(row.get("quantity", 0))
            if quantity != 0:
                clean_rows.append(row.copy())  # Keep rows where quantity is not 0
        except (ValueError, TypeError):
            continue  # Skip rows where quantity is not a valid number
    return clean_rows
