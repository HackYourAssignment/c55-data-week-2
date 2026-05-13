# AI Debug Report — Task 2

While building Task 1 (the Cleaner Pipeline), you will encounter at least one bug. (If not, introduce one intentionally — pick the most surprising thing about Python you noticed this week and break it.)

Use an LLM (ChatGPT, Claude, etc.) to help you debug it, then fill in the four sections below. The goal is not "the AI fixed it"; the goal is showing you understood what was broken, what the AI suggested, and whether you accepted or pushed back.

Aim for 100-200 words per section. Bullet points are fine.

## The Error

What went wrong? Paste the traceback or the wrong-output sample. Include the file and the line you were running when it broke.

```
(paste here)
```
data = filter_zero_quantity(data)
  File "/Users/barbari/Desktop/c55-data-week-2/task-1/src/transforms.py", line 50, in filter_zero_quantity
    return []
TypeError: 'NoneType' object is not iterable


def filter_zero_quantity(rows: list[dict]) -> list[dict]:
    """Remove rows where quantity is 0."""
    # TODO: implement.
    return [
        row for row in rows 
        if row.get("quantity", 0) != 0 ]

      


## The Prompt

What did you ask the AI? Paste the actual prompt verbatim. (Include the code or stack trace you pasted alongside it; do NOT include any real `.env` values, API keys, or PII — replace those with `<REDACTED>`.)

```
(paste here)
```
i pasted this  data = filter_zero_quantity(data)
in filter_zero_quantity
    return [
TypeError: 'NoneType' object is not iterable]
and  asked what is the problem 

## The Solution

What did the AI suggest? Did it work on the first try? Did you have to follow up? Paste the final code change (a small diff is best).

```
(paste here)
```
the AI suggested that the issue caused bt rows being none which made the list comprehension fail because none is not iterable .
it recomended either fixing the source of rows so that it always returns a list or adding a safety check inside the function to handle none. 
It did not work on the first try because the problem was not in the list comprehension itself but in how rows was being passed into the function, so a follow-up explanation was needed to clarify that the real fix had to be applied upstream or by guarding against None. The final code change suggested was adding a simple check at the start of the function
## Reflection

Did you understand *why* the original code was broken before the AI told you? If not, what was the gap in your mental model? If you understood it before asking, why did you still ask the AI — speed, second opinion, or something else?

(write here, ~100 words)

At first, I didn’t fully understand the real cause of the error. I assumed the issue might be inside the list comprehension itself or the condition on quantity, but I didn’t immediately realize that rows itself could be None. The gap in my understanding was not considering that the input variable might be coming from an earlier function that returned None instead of a list. 
I still asked the AI because I wanted confirmation and a faster way to pinpoint the exact cause instead of guessing through trial and error. It helped me quickly narrow it down to the real source of the bug.