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
    # TODO: implement. Return a new list, do not mutate `rows`.
    return [
        row for row in rows
        if str(row.get("product_name","")).strip() and float(row.get("price",0))>= 0 
           ]

       
def clean_fields(rows: list[dict]) -> list[dict]:
    """Clean string fields:

    - product_name: strip + title-case
    - customer_email: strip + lowercase
    - category: default to "Unknown" if missing or empty

    Return a new list. Do not mutate the input rows.
    """
    # TODO: implement.
    cleaned =[]
    for row in rows :
     new_row = {**row,
    "product_name": row.get("product_name", "").strip().title(),
    "customer_email": row.get("customer_email", "").strip().lower(),
    "category": row.get("category") or "Unknown",
}
     cleaned.append(new_row)
    return cleaned

def filter_zero_quantity(rows: list[dict]) -> list[dict]:
    """Remove rows where quantity is 0."""
    # TODO: implement.
    if rows is None:
     return[]
    return [
        row for row in rows 
        if int(row.get("quantity", 0)) != 0 ]


def calculate_revenue(rows: list[dict], vat_rate: float = 0.21) -> list[dict]:
    """Add 'revenue' (price * quantity) and 'vat' (revenue * vat_rate) fields.

    Round both to 2 decimal places. Coerce price/quantity from string if needed.
    """
    # TODO: implement.
    result =[]
    for row in rows :

        price = float(row.get("price",0))
        quantity =int(row.get("quantity",0))

        revenue = round(price * quantity,2)
        vat = round(revenue * vat_rate,2)
       
        new_row = { **row,
           "revenue" : revenue,
           "vat" : vat }
        
        result.append(new_row)
    return result



