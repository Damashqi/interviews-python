# Python Interview Assignments

## What is this repository for?
This repository is used as a **live coding exercise during a technical interview** for Python developers.
It contains a small set of **practical programming and algorithmic assignments**, each backed by unit tests.

The goal is **not** to trick you or test memorization, but to understand how you:
- Think through problems
- Write readable, correct code
- Communicate while solving problems
- Work collaboratively with another developer

---

## How the interview works
- You will **share your screen** during the interview
- We will work through the assignments **together**
- You are encouraged to **think out loud**
- Ask questions, explain tradeoffs, and discuss alternatives

There are **no trick questions** and no “gotcha” moments.

---

## Rules
- ✅ You may use **Google or any search engine**
- ❌ **AI tools are not permitted**
- ❌ Do not modify test files
- ✅ Focus on correctness and clarity over cleverness

---

## Assignments
The assignments are located in the `src/` directory.
Each file contains a function or class with a `NotImplementedError`.

Your task is to implement the code so that the corresponding tests in `tests/` pass.

### Core Python
- `data_filtering.py` — list/dict processing
- `password_validator.py` — string logic and conditions
- `counter.py` — state and basic OOP

### Algorithms
- `frequency_count.py` — frequency counting with hash maps
- `two_sum.py` — algorithm optimization
- `fibonacci.py` — iteration vs recursion

---

## Running the tests

### Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Run all tests
```bash
pytest
```

### Run a single assignment
```bash
pytest tests/test_two_sum.py
```

---

## What we are evaluating
You are **not** expected to know everything.

We are evaluating:
- Problem solving approach
- Code readability and structure
- Ability to reason about edge cases
- Communication and collaboration
- Willingness to ask questions

---

## Time expectation
This exercise is designed to take approximately:

**30–45 minutes**

Not all assignments must be completed.
Depth of understanding is more important than finishing everything.

---

Good luck — and enjoy the session!
