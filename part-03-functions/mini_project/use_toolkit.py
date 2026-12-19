"""
text_toolkit.py - Part 03 mini project: a reusable Text Toolkit for AI apps

This file is a MODULE: a collection of functions that other files can import.
Each function does ONE small job that you'll need in almost every LLM project:

    clean_text       tidy messy user input
    truncate         shorten text that is too long
    estimate_tokens  roughly count tokens
    estimate_cost    roughly price a request
    redact_emails    hide email addresses before sending text to a model
    chunk_text       split a long document into pieces
    build_messages   create the message list chat APIs expect
    trim_history     keep only the newest messages that fit a token budget

Two ways to use it:

  1. IMPORT it from another file (see use_toolkit.py):
         from text_toolkit import clean_text, estimate_tokens

  2. RUN it directly to execute its self-checks:
         python mini_project/text_toolkit.py
"""


CHARS_PER_TOKEN = 4

def clean_text(text: str) -> str:
    """Collapse every run of spaces, tabs and newlines into one space, and strip the ends.

    Example: clean_text("  hello     world ") -> "hello world"
    """
    # split() with no argument splits on ANY whitespace and drops empty pieces.
    # " ".join(...) glues the words back together with single spaces.

    return " ".join(text.split())

def truncate(text: str, max_chars: int = 100, suffix: str = "...") -> str:
    """ 
    Keep the first `max_chars` characters and add `suffix` if the text was cut.

    Text that is already short enough is returned unchanged.
    """

    if len(text) <= max_chars:
        return text
    return text[:max_chars] + suffix

