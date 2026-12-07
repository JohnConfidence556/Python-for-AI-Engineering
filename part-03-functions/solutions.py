"""
solutions.py - Part 03 solutions

Try the exercises first! Then compare your answers here.
There is often more than one correct way; yours may differ and still be right.

Run:  python solutions.py   (every line should show ✅)
"""


def check(label, got, expected):
    if got == expected:
        print(f"✅ {label}")
    elif got is None:
        print(f"⬜ {label}: not done yet")
    else:
        print(f"❌ {label}: expected {expected!r} but got {got!r}")


# Exercise 1: Your first function
def greet(name):
    return f"Hello, {name}!"     # `return` hands the value back to the caller


check("1 greet", greet("PJ"), "Hello, PJ!")


# Exercise 2: Return a number
def estimate_tokens(text):
    if text == "":
        return 0                  # early return: nothing more to do
    return max(1, len(text) // 4)  # max() guarantees at least 1


check("2a estimate_tokens normal", estimate_tokens("a" * 400), 100)
check("2b estimate_tokens short", estimate_tokens("Hi"), 1)
check("2c estimate_tokens empty", estimate_tokens(""), 0)


# Exercise 3: Return True or False
def is_valid_temperature(value):
    return 0 <= value <= 1        # a comparison already IS a True/False value


check("3a valid 0.7", is_valid_temperature(0.7), True)
check("3b valid 0 (edge)", is_valid_temperature(0), True)
check("3c valid 1 (edge)", is_valid_temperature(1), True)
check("3d invalid 1.5", is_valid_temperature(1.5), False)
check("3e invalid -0.1", is_valid_temperature(-0.1), False)


# Exercise 4: Clean text
def clean_text(text):
    return " ".join(text.split())


check("4 clean_text", clean_text("  Hello    world \n again "), "Hello world again")


# Exercise 5: Default arguments
def build_prompt(question, tone="friendly"):
    return f"Answer in a {tone} tone.\nQuestion: {question}"


check("5a default tone", build_prompt("What is RAG?"),
      "Answer in a friendly tone.\nQuestion: What is RAG?")
check("5b keyword tone", build_prompt("What is RAG?", tone="formal"),
      "Answer in a formal tone.\nQuestion: What is RAG?")


# Exercise 6: Return two values
def token_summary(input_tokens, output_tokens):
    total_tokens = input_tokens + output_tokens
    output_share = round(output_tokens / total_tokens, 2)
    return total_tokens, output_share     # no brackets needed: this is a tuple


check("6a token_summary", token_summary(1200, 350), (1550, 0.23))
check("6b token_summary", token_summary(100, 100), (200, 0.5))

total, share = token_summary(1200, 350)   # unpacking, just like Part 02


# Exercise 7: *args
def average(*numbers):
    if len(numbers) == 0:         # guard clause: avoid dividing by zero
        return 0
    return sum(numbers) / len(numbers)


check("7a average three", average(2, 4, 6), 4.0)
check("7b average one", average(10), 10.0)
check("7c average none", average(), 0)


# Exercise 8: **kwargs
def make_request(prompt, **settings):
    # ** inside a dict literal "spreads" another dictionary into this one
    return {"prompt": prompt, **settings}


check("8a make_request settings", make_request("Hi", temperature=0.2, max_tokens=50),
      {"prompt": "Hi", "temperature": 0.2, "max_tokens": 50})
check("8b make_request none", make_request("Hi"), {"prompt": "Hi"})


# Exercise 9: Lambda as a sort key
documents = [
    {"name": "a.txt", "score": 0.4},
    {"name": "b.txt", "score": 0.9},
    {"name": "c.txt", "score": 0.7},
]
# key= tells sorted() WHAT to compare. The lambda takes one document and
# returns its score, so documents are ordered by score.
ranked = sorted(documents, key=lambda doc: doc["score"], reverse=True)
ranked_names = [doc["name"] for doc in ranked]

check("9a ranked_names", ranked_names, ["b.txt", "c.txt", "a.txt"])

words = ["transformer", "tokens", "ai"]
shortest = min(words, key=lambda word: len(word))   # min(words, key=len) also works

check("9b shortest", shortest, "ai")


# Exercise 10 (challenge): Trim a chat history
def trim_history(messages, token_budget):
    kept = []
    used = 0
    for message in reversed(messages):                 # newest first
        tokens = estimate_tokens(message["content"])   # reuse Exercise 2
        if used + tokens > token_budget:
            break                                      # first message that doesn't fit
        kept.insert(0, message)                        # front, to keep original order
        used += tokens
    return kept


chat = [
    {"role": "user", "content": "a" * 40},       # 10 tokens
    {"role": "assistant", "content": "b" * 20},  # 5 tokens
    {"role": "user", "content": "c" * 32},       # 8 tokens
    {"role": "assistant", "content": "d" * 16},  # 4 tokens
]

check("10a budget 20", trim_history(chat, 20), chat[1:])
check("10b budget 3 (nothing fits)", trim_history(chat, 3), [])
check("10c budget 100 (everything fits)", trim_history(chat, 100), chat)
