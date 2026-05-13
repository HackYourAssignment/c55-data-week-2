# AI Debug Report — Task 2

While building Task 1 (the Cleaner Pipeline), you will encounter at least one bug. (If not, introduce one intentionally — pick the most surprising thing about Python you noticed this week and break it.)

Use an LLM (ChatGPT, Claude, etc.) to help you debug it, then fill in the four sections below. The goal is not "the AI fixed it"; the goal is showing you understood what was broken, what the AI suggested, and whether you accepted or pushed back.

Aim for 100-200 words per section. Bullet points are fine.

## The Error

What went wrong? Paste the traceback or the wrong-output sample. Include the file and the line you were running when it broke.

While implementing the `write_csv()` function in `pipeline.py`, I forgot to open the file in write mode. My original code used:

```python
with open(path, newline="", encoding="utf-8") as f:
```

Because of this Python opened the file in read mode by default. When the pipeline tried to write rows using csv.DictWriter, it failed because the file was not writable.

## The Prompt

What did you ask the AI? Paste the actual prompt verbatim. (Include the code or stack trace you pasted alongside it; do NOT include any real `.env` values, API keys, or PII — replace those with `<REDACTED>`.)

## The Prompt

I asked ChatGPT:

I think there might be something wrong with my write_cs() function. I am using csv.DictWriter correctly, but I am not sure if open() allows writing.

```python
def write_csv(rows: list[dict], path: str) -> None:
    with open(path, newline="", encoding="utf-8") as f:
        if not rows:
            return

        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
```

## The Solution

What did the AI suggest? Did it work on the first try? Did you have to follow up? Paste the final code change (a small diff is best).

ChatGPT pointed out that I forgot to add "w" mode to the open() call. Python opens files in read mode by default, so the file could not be written to. The AI suggested changing the code to:

```python
 with open(path, "w", newline="", encoding="utf-8") as f:
```

## Reflection

Did you understand _why_ the original code was broken before the AI told you? If not, what was the gap in your mental model? If you understood it before asking, why did you still ask the AI — speed, second opinion, or something else?

understood that write_csv() needed to create and save a CSV file, but I forgot that open() defaults to read mode if no mode is provided, because I focused more on the csv.DictWriter logic than on the file opening step itself. I asked the AI because I wanted a quick review before running the pipeline, and it helped catch a small but important mistake immediately. This reminded me that many bugs come from defaults and small details rather than complex logic
