"""Configuration loader.

Read INPUT_PATH and OUTPUT_PATH from a .env file (see .env.example for the
expected variable names) and expose them as named imports.

Tasks (see chapter Task 1):
  1. Use python-dotenv's load_dotenv() to read the .env file.
  2. Read INPUT_PATH and OUTPUT_PATH from os.environ.
  3. Raise ValueError if either is missing — do NOT let None silently propagate.
"""
import os

from dotenv import load_dotenv


# Load .env values into os.environ before they're read by _required().
# (Step 1 from the docstring above; already wired up so the rest of the
# module can rely on os.environ being populated.)
load_dotenv()
input_path = (os.environ["INPUT_PATH"])
output_path =(os.environ["OUTPUT_PATH"])


def _required(name: str) -> str:
    """Read an env var; fail loudly if missing."""
    # TODO 2: Read os.environ[name]; if not set, raise ValueError with a
    # message that names the missing variable AND points at .env.example.
    value = os.environ.get(name)
    if not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value

if not input_path:
    raise ValueError("Missing required environment variable: INPUT_PATH")
if not output_path:
     raise ValueError("Missing required environment variable: OUTPUT_PATH")

# TODO 3: Replace the placeholder lines below by calling _required(...) for
# each variable. INPUT_PATH and OUTPUT_PATH must be importable from this
# module by the rest of the pipeline as a relative import
# (`from .config import INPUT_PATH, ...`), since the pipeline runs as
# `python -m src.pipeline`.
INPUT_PATH: str = _required("INPUT_PATH")  # TODO: _required("INPUT_PATH")
OUTPUT_PATH: str = _required("OUTPUT_PATH")  # TODO: _required("OUTPUT_PATH")
