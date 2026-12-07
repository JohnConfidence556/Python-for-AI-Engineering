"""
exercises.py - Part 03 practice

How to use this file:
  1. Read each exercise.
  2. Write your code inside the function (replace the `pass` line).
  3. Run:  python exercises.py
  4. Each exercise prints ✅ (correct), ❌ (wrong) or ⬜ (not done yet).

Try every exercise before opening solutions.py. Getting stuck is part of learning.
"""


# -----------------------------------------------------------------------------
# You can finally read this helper! It is a function with three parameters.
# It compares what YOUR function returned (`got`) with what we expected, and
# prints the result. `pass` means "do nothing", so a function that is still
# only `pass` returns None, and shows ⬜ below.
# -----------------------------------------------------------------------------
def check(label, got, expected):
    if got == expected:
        print(f"✅ {label}")
    elif got is None:
        print(f"⬜ {label}: not done yet")
    else:
        print(f"❌ {label}: expected {expected!r} but got {got!r}")


# -----------------------------------------------------------------------------
# Exercise 1: Your first function
# Return the text "Hello, <name>!" (use an f-string).
# -----------------------------------------------------------------------------
def greet(name):
    pass  # TODO


check("1 greet", greet("PJ"), "Hello, PJ!")


# -----------------------------------------------------------------------------
# Exercise 2: Return a number
# Estimate tokens: len(text) // 4, but at least 1 for any non-empty text.
# Empty text ("") should return 0.
# -----------------------------------------------------------------------------
def estimate_tokens(text):
    pass  # TODO


check("2a estimate_tokens normal", estimate_tokens("a" * 400), 100)
check("2b estimate_tokens short", estimate_tokens("Hi"), 1)
check("2c estimate_tokens empty", estimate_tokens(""), 0)


# -----------------------------------------------------------------------------
# Exercise 3: Return True or False
# A temperature is valid when it is between 0 and 1 INCLUDING both ends.
# -----------------------------------------------------------------------------
def is_valid_temperature(value):
    pass  # TODO


check("3a valid 0.7", is_valid_temperature(0.7), True)
check("3b valid 0 (edge)", is_valid_temperature(0), True)
check("3c valid 1 (edge)", is_valid_temperature(1), True)
check("3d invalid 1.5", is_valid_temperature(1.5), False)
check("3e invalid -0.1", is_valid_temperature(-0.1), False)


# -----------------------------------------------------------------------------
# Exercise 4: Clean text
# Remove extra whitespace everywhere (including newlines) and at both ends.
# Keep the capital letters as they are.
# Hint: " ".join(text.split())
# -----------------------------------------------------------------------------
def clean_text(text):
    pass  # TODO


check("4 clean_text", clean_text("  Hello    world \n again "), "Hello world again")


# -----------------------------------------------------------------------------
# Exercise 5: Default arguments
# Return exactly:  Answer in a <tone> tone.\nQuestion: <question>
# `tone` should be "friendly" if the caller doesn't provide one.
# -----------------------------------------------------------------------------
def build_prompt(question, tone="friendly"):
    pass  # TODO


check("5a default tone", build_prompt("What is RAG?"),
      "Answer in a friendly tone.\nQuestion: What is RAG?")
check("5b keyword tone", build_prompt("What is RAG?", tone="formal"),
      "Answer in a formal tone.\nQuestion: What is RAG?")


# -----------------------------------------------------------------------------
# Exercise 6: Return two values
# Return a tuple: (total_tokens, output_share)
#   total_tokens = input_tokens + output_tokens
#   output_share = output_tokens / total_tokens, rounded to 2 decimal places
# -----------------------------------------------------------------------------
def token_summary(input_tokens, output_tokens):
    pass  # TODO


check("6a token_summary", token_summary(1200, 350), (1550, 0.23))
check("6b token_summary", token_summary(100, 100), (200, 0.5))

# Bonus (no check): unpack the result in ONE line, like Part 02
# total, share = token_summary(1200, 350)


# -----------------------------------------------------------------------------
# Exercise 7: *args (any number of arguments)
# Return the average of all the numbers given. If none are given, return 0.
# Inside the function, `numbers` is a tuple of everything passed in.
# -----------------------------------------------------------------------------
def average(*numbers):
    pass  # TODO


check("7a average three", average(2, 4, 6), 4.0)
check("7b average one", average(10), 10.0)
check("7c average none", average(), 0)


# -----------------------------------------------------------------------------
# Exercise 8: **kwargs (any number of keyword arguments)
# Return a dictionary with the prompt stored under "prompt", plus every extra
# keyword setting that was passed in.
# Inside the function, `settings` is a dictionary.
# Hint: {"prompt": prompt, **settings}
# -----------------------------------------------------------------------------
def make_request(prompt, **settings):
    pass  # TODO


check("8a make_request settings", make_request("Hi", temperature=0.2, max_tokens=50),
      {"prompt": "Hi", "temperature": 0.2, "max_tokens": 50})
check("8b make_request none", make_request("Hi"), {"prompt": "Hi"})


# -----------------------------------------------------------------------------
# Exercise 9: Lambda as a sort key
# Use sorted() with a lambda to rank documents by score, highest first.
# Then store just the names, in that order.
# Hint: sorted(documents, key=lambda doc: ..., reverse=True)
# -----------------------------------------------------------------------------
documents = [
    {"name": "a.txt", "score": 0.4},
    {"name": "b.txt", "score": 0.9},
    {"name": "c.txt", "score": 0.7},
]
ranked_names = None  # TODO: sort documents, then build a list of names

check("9a ranked_names", ranked_names, ["b.txt", "c.txt", "a.txt"])

words = ["transformer", "tokens", "ai"]
shortest = None  # TODO: min(words, key=lambda ...)

check("9b shortest", shortest, "ai")


# -----------------------------------------------------------------------------
# Exercise 10 (challenge): Trim a chat history
# Keep the NEWEST messages that fit inside `token_budget`.
#   - Estimate each message's tokens with the estimate_tokens() you wrote in
#     Exercise 2 (a function calling a function!)
#   - Walk from newest to oldest. Stop at the first message that doesn't fit.
#   - Return the kept messages in their ORIGINAL order (oldest first).
# Hint: this is the budget loop from Part 02, wrapped in a function.
# -----------------------------------------------------------------------------
def trim_history(messages, token_budget):
    pass  # TODO


chat = [
    {"role": "user", "content": "a" * 40},       # 10 tokens
    {"role": "assistant", "content": "b" * 20},  # 5 tokens
    {"role": "user", "content": "c" * 32},       # 8 tokens
    {"role": "assistant", "content": "d" * 16},  # 4 tokens
]

check("10a budget 20", trim_history(chat, 20), chat[1:])
check("10b budget 3 (nothing fits)", trim_history(chat, 3), [])
check("10c budget 100 (everything fits)", trim_history(chat, 100), chat)
