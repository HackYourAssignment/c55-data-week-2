# AI Debug Report — Task 2

While building Task 1 (the Cleaner Pipeline), you will encounter at least one bug. (If not, introduce one intentionally — pick the most surprising thing about Python you noticed this week and break it.)

Use an LLM (ChatGPT, Claude, etc.) to help you debug it, then fill in the four sections below. The goal is not "the AI fixed it"; the goal is showing you understood what was broken, what the AI suggested, and whether you accepted or pushed back.

Aim for 100-200 words per section. Bullet points are fine.

## The Error

What went wrong? Paste the traceback or the wrong-output sample. Include the file and the line you were running when it broke.

```
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "C:\Users\Bader\Desktop\da\c55-data-week-2\task-1\src\pipeline.py", line 25, in <module>
    from .transforms import (
  File "C:\Users\Bader\Desktop\da\c55-data-week-2\task-1\src\transforms.py", line 76, in <module>
    raw_rows = _required(INPUT_PATH)
               ^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Bader\Desktop\da\c55-data-week-2\task-1\src\config.py", line 28, in _required
    raise ValueError(f"Missing required environment variable: {name}")
ValueError: Missing required environment variable: data/messy_sales.csv
```

## The Prompt

What did you ask the AI? Paste the actual prompt verbatim. (Include the code or stack trace you pasted alongside it; do NOT include any real `.env` values, API keys, or PII — replace those with `<REDACTED>`.)

```
Traceback (most recent call last): File "<frozen runpy>", line 198, in _run_module_as_main File "<frozen runpy>", line 88, in _run_code File "C:\Users\Bader\Desktop\da\c55-data-week-2\task-1\src\pipeline.py", line 25, in <module> from .transforms import ( File "C:\Users\Bader\Desktop\da\c55-data-week-2\task-1\src\transforms.py", line 76, in <module> raw_rows = _required(INPUT_PATH) ^^^^^^^^^^^^^^^^^^^^^ File "C:\Users\Bader\Desktop\da\c55-data-week-2\task-1\src\config.py", line 28, in _required raise ValueError(f"Missing required environment variable: {name}") ValueError: Missing required environment variable: data/messy_sales.csv```


then>

INPUT_PATH: str = _required(INPUT_PATH)
OUTPUT_PATH: str = _required(OUTPUT_PATH)

## The Solution

What did the AI suggest? Did it work on the first try? Did you have to follow up? Paste the final code change (a small diff is best).

```

AI suggested 4 complicated steps till i pasted  this "INPUT_PATH: str = _required(INPUT_PATH)
OUTPUT_PATH: str = _required(OUTPUT_PATH)"

then gave solution immediatley with alot of extra un needed info
INPUT_PATH: str = _required("INPUT_PATH")
OUTPUT_PATH: str = _required("OUTPUT_PATH")

i forgot qoutes around input_path/output_path was fixed
```

## Reflection

Did you understand *why* the original code was broken before the AI told you? If not, what was the gap in your mental model? If you understood it before asking, why did you still ask the AI — speed, second opinion, or something else?

(i did understand what AI told i simply couldnt see that i have missed the qoutes, trying to debug it would've taken much longer and much more effort. asking AI is faster and simpler)
