# Part 03: Functions

**Time needed:** 4-5 hours
**Prerequisites:** [Part 02](../part-02-collections-and-loops) (lists, dicts, loops, comprehensions)
**Goal:** Package code into reusable, testable functions, the unit that every LLM call, agent tool and processing pipeline is built from.

---

## Why this matters for AI engineering

You'll write the same jobs again and again: clean a message, build a prompt, estimate a cost, trim a chat history. A **function** lets you write each one once and use it everywhere.

| In AI engineering... | ...is a function |
|---|---|
| calling a model | `ask_llm(prompt, **settings)` |
| one step of text preprocessing | `clean_text(text)` |
| something an AI agent can do | a **tool** (`get_weather(city)`) |
| checking a model's answer | `is_valid_response(data)` |

Settings pass through as `**kwargs`, tools are looked up in a dictionary of functions, and Pydantic and FastAPI (later parts) are driven by type hints. This part covers all of that groundwork.

---

## What's in this folder

| File | What to do with it |
|---|---|
| `lesson.ipynb` | **Start here.** Run it cell by cell and change the code as you go |
| `exercises.py` | 10 exercises where **you write the functions**. Run `python exercises.py` |
| `mini_project/text_toolkit.py` | A reusable module of 8 AI helper functions, with self-checks |
| `mini_project/use_toolkit.py` | Imports the toolkit and runs a real pipeline on messy text |
| `solutions.py` | Peek only after you've tried each exercise |

---

## What you'll learn

1. **Defining and calling** functions: `def`, parameters, arguments
2. **`return` vs `print`**, early returns, returning several values as a tuple
3. **Parameters**: positional, keyword, defaults, `*args`, `**kwargs`, and unpacking with `*` and `**`
4. **The mutable default gotcha** (never use `[]` or `{}` as a default)
5. **Scope**: local vs outer variables, and why to pass in and return out
6. **Docstrings and type hints**: `def f(text: str, n: int = 3) -> list[str]:`
7. **`lambda`** and `key=` for sorting, `min` and `max`
8. **Functions as values**: processing pipelines and tool dispatch (a preview of AI agents)
9. **Modules**: putting functions in a `.py` file and importing them

---

## How to work through this part

1. Open `lesson.ipynb` in VS Code and select your `.venv` kernel. Run every cell and **change values to see what happens**.
2. Open `exercises.py`. Each exercise is a function with `pass` inside. Replace `pass` with your code, then run:

   ```bash
   python exercises.py
   ```

   You'll see ⬜ for anything unstarted, ❌ for wrong answers and ✅ as you get them right.
3. Run the mini project:

   ```bash
   python mini_project/text_toolkit.py     # runs the self-checks
   python mini_project/use_toolkit.py      # uses the toolkit on messy text
   ```

4. Compare with `solutions.py`.

---

## Mini project: Text Toolkit

One file of small functions you'll reuse for the rest of the course, and another that imports and uses them.

| Function | Job |
|---|---|
| `clean_text` | collapse messy whitespace |
| `truncate` | shorten long text with `...` |
| `estimate_tokens` | rough token count |
| `estimate_cost` | rough dollar cost of a request |
| `redact_emails` | hide email addresses before sending text to a model |
| `chunk_text` | split a long document into pieces |
| `build_messages` | create the chat message list (system, history, user) |
| `trim_history` | keep only the newest messages that fit a token budget |

`use_toolkit.py` chains them into a **pipeline** (clean, redact, truncate), then reports size, cost, chunks and trimmed history:

```
SIZE AND COST (example prices)
--------------------------------------------------------
Input tokens (est.) : ~49
Reply tokens (est.) : ~200
Cost per request    : $0.003147
Cost per 10,000     : $31.47

CHUNKS (2 pieces of up to 100 characters)
--------------------------------------------------------
1. 'Hi team, I\'m having trouble with my order #4821. The tracking page says "delivered" but nothing arri'
2. 'ved. Please email me at [EMAIL] or reply to [EMAIL], and let me know what you can do!! Thanks, Ada'
```

> **The prices are made up for practice.** Always check your provider's pricing page before budgeting.

Note how chunk 1 cuts the word "arrived" in half. That's the limitation of this simple chunker, and a good thing to improve.

**Stretch goals:**
- Make `chunk_text` break on spaces instead of mid-word.
- Make `trim_history` always keep the system message, however old it is. (Real chatbots do this.)
- Add a `count_words(text)` function that returns a dictionary of word counts.
- Add a `mask_phone_numbers(text)` function in the style of `redact_emails`.
- Add three more `assert` lines to the self-checks.

---

## Common mistakes

- Writing `say_hello` instead of `say_hello()`: that names the function but doesn't call it
- Using `print` where you needed `return`, so the caller receives `None`
- Putting code after a `return` (it never runs)
- `def f(items=[])`: the list is shared across calls. Default to `None` instead
- Assigning to an outer variable inside a function, which creates a separate local one
- A parameter without a default after one with a default (`SyntaxError`)
- Forgetting the colon after `def ...()` or forgetting to indent the body

---

## Checklist

- [ ] I can explain the difference between `print` and `return`
- [ ] I can write a function with default arguments and call it by keyword
- [ ] I know why `def f(items=[])` is a bug
- [ ] I can explain what `*args` and `**kwargs` collect
- [ ] I can write type hints and a docstring for a function
- [ ] I can sort a list of dicts with `sorted(..., key=lambda ...)`
- [ ] I can import functions from my own `.py` file
- [ ] All 10 exercises show ✅
- [ ] I ran both mini project files

**Next:** Part 04, error handling and file handling (`try`/`except`, reading and writing JSON and CSV, `pathlib`, logging).
