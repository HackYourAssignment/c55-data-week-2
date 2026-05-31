# AI Debug Report — Task 2

While building Task 1 (the Cleaner Pipeline), you will encounter at least one bug. (If not, introduce one intentionally — pick the most surprising thing about Python you noticed this week and break it.)

Use an LLM (ChatGPT, Claude, etc.) to help you debug it, then fill in the four sections below. The goal is not "the AI fixed it"; the goal is showing you understood what was broken, what the AI suggested, and whether you accepted or pushed back.

Aim for 100-200 words per section. Bullet points are fine.

## The Error

What went wrong? Paste the traceback or the wrong-output sample. Include the file and the line you were running when it broke.

```
File: task-1/tests/test_transforms.py
Command I ran:
python -m pytest tests/ -v
Traceback / error output:
(.venv) pavel@Pavels-MacBook-Air task-1 % python -m pytest tests/ -v
============================================ test session starts =============================================
platform darwin -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /Users/pavel/Desktop/data _learn/c55-data-week-2/.venv/bin/python
cachedir: .pytest_cache
rootdir: /Users/pavel/Desktop/data _learn/c55-data-week-2/task-1
collected 0 items / 1 error
=================================================== ERRORS ===================================================
_________________________________ ERROR collecting tests/test_transforms.py __________________________________
In test_clean_fields_normalizes_names: function uses no argument 'raw_name'
========================================== short test summary info ===========================================
ERROR tests/test_transforms.py - Failed: In test_clean_fields_normalizes_names: function uses no argument 'raw_name'
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
============================================== 1 error in 0.06s ==============================================
I was trying to use @pytest.mark.parametrize for test_clean_fields_normalizes_names, but pytest failed before running any tests. The issue happened during test collection, not inside the transform function itself.
```

## The Prompt

What did you ask the AI? Paste the actual prompt verbatim. (Include the code or stack trace you pasted alongside it; do NOT include any real `.env` values, API keys, or PII — replace those with `<REDACTED>`.)

```
I am writing pytest tests for pure transform functions.
I get this error:
In test_clean_fields_normalizes_names: function uses no argument 'raw_name'
Here is my test code:

import pytest

from src.transforms import (
    calculate_revenue,
    clean_fields,
    remove_invalid,
)

@pytest.mark.parametrize(
    "raw_name, raw_email, expected_name, expected_email",
    [
        ("  laptop stand  ", "  USER@EXAMPLE.COM  ", "Laptop Stand", "user@example.com"),
        ("MOUSE", "CUSTOMER@MAIL.COM", "Mouse", "customer@mail.com"),
    ],
)
def test_clean_fields_normalizes_names():
    rows = [
        {
            "product_name": "  laptop stand  ",
            "customer_email": "  USER@EXAMPLE.COM  ",
            "category": "accessories",
        }
    ]

    result = clean_fields(rows)

    assert result[0]["product_name"] == "Laptop Stand"
    assert result[0]["customer_email"] == "user@example.com"

Why does pytest say that the function uses no argument 'raw_name' and how should I fix it?
```

## The Solution

What did the AI suggest? Did it work on the first try? Did you have to follow up? Paste the final code change (a small diff is best).

```
The AI explained that `@pytest.mark.parametrize` passes values into the test function as arguments. I had listed four argument names in the decorator:
```python
"raw_name, raw_email, expected_name, expected_email"

but my test function did not accept those arguments:

def test_clean_fields_normalizes_names():

So pytest could not inject the parametrized values. I decided not to remove parametrize, because this chapter specifically introduced it as a useful pytest pattern. Instead, I fixed the test by adding the same four arguments to the function signature and using them inside the test data and assertions.

 @pytest.mark.parametrize(
     "raw_name, raw_email, expected_name, expected_email",
     [
         ("  laptop stand  ", "  USER@EXAMPLE.COM  ", "Laptop Stand", "user@example.com"),
         ("MOUSE", "CUSTOMER@MAIL.COM", "Mouse", "customer@mail.com"),
     ],
 )
-def test_clean_fields_normalizes_names():
+def test_clean_fields_normalizes_names(
+    raw_name: str,
+    raw_email: str,
+    expected_name: str,
+    expected_email: str,
+):
     rows = [
         {
-            "product_name": "  laptop stand  ",
-            "customer_email": "  USER@EXAMPLE.COM  ",
+            "product_name": raw_name,
+            "customer_email": raw_email,
             "category": "accessories",
         }
     ]

     result = clean_fields(rows)

-    assert result[0]["product_name"] == "Laptop Stand"
-    assert result[0]["customer_email"] == "user@example.com"
+    assert result[0]["product_name"] == expected_name
+    assert result[0]["customer_email"] == expected_email

This worked after the function signature matched the parameter names from the decorator.
```

## Reflection

Did you understand *why* the original code was broken before the AI told you? If not, what was the gap in your mental model? If you understood it before asking, why did you still ask the AI — speed, second opinion, or something else?

I did not fully understand the error before asking the AI. I thought @pytest.mark.parametrize was mostly a way to attach several examples to one test, but I missed the exact mechanism: pytest calls the test function once per example and injects the values by matching the names from the decorator to the function arguments. My decorator declared raw_name, raw_email, expected_name, and expected_email, but the function accepted no arguments, so pytest failed during collection. The important lesson is that decorators are not comments; they change how the function is called. I kept parametrize because it made the test stronger and matched the chapter’s pytest pattern.
