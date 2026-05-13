# AI Debug Report — Task 2

While building Task 1 (the Cleaner Pipeline), you will encounter at least one bug. (If not, introduce one intentionally — pick the most surprising thing about Python you noticed this week and break it.)

Use an LLM (ChatGPT, Claude, etc.) to help you debug it, then fill in the four sections below. The goal is not "the AI fixed it"; the goal is showing you understood what was broken, what the AI suggested, and whether you accepted or pushed back.

Aim for 100-200 words per section. Bullet points are fine.

## The Error

What went wrong? Paste the traceback or the wrong-output sample. Include the file and the line you were running when it broke.

```
(paste here)
Python was not found; run without arguments to install from the Microsoft Store, or disable this shortcut from Settings > Apps > Advanced app settings > App execution aliases.
WARN: pip install failed; pipeline may fail with ModuleNotFoundError
Task 1 (Cleaner Pipeline): 10/60 — pipeline failed to run: Python was not found; run without arguments to install from the Microsoft Store, or disable this shortcut from Settings > Apps > Advanced app settings > App execution aliases.
```

## The Prompt

What did you ask the AI? Paste the actual prompt verbatim. (Include the code or stack trace you pasted alongside it; do NOT include any real `.env` values, API keys, or PII — replace those with `<REDACTED>`.)

/Users/Gebruiker/c55-data-week-2/task-1/tests/test_transforms.py
Traceback (most recent call last):
  File "c:\Users\Gebruiker\c55-data-week-2\task-1\tests\test_transforms.py", line 9, in <module>
    import pytest
ModuleNotFoundError: No module named 'pytest'
PS C:\Users\Gebruiker\   installed pytest but error still remains
```
(paste here)
```

## The Solution

What did the AI suggest? Did it work on the first try? Did you have to follow up? Paste the final code change (a small diff is best).

```
(paste here)
The problem is pytest is installed globally but not in your project's virtual environment.
```

## Reflection

Did you understand *why* the original code was broken before the AI told you? If not, what was the gap in your mental model? If you understood it before asking, why did you still ask the AI — speed, second opinion, or something else?

(write here, ~100 words)
I discovered i have two pythons installed in my computer and the one needed was not the default path for execution