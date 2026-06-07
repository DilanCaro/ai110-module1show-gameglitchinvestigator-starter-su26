# AI Interactions Log

> **Stretch features only.** Only fill in the sections that apply to stretch features you attempted. If you did not attempt a stretch feature, leave its section blank or delete it. This file is not required for the core project.

---

## Agent Workflow (SF8)

> Document your experience using an AI agent (e.g., Cursor Agent, Claude, Copilot) to make multi-step changes autonomously.

**What task did you give the agent?**

<!-- Describe the goal you asked the agent to accomplish -->

**What did the agent do?**

<!-- List the steps the agent took (files edited, commands run, etc.) -->

**What did you have to verify or fix manually?**

<!-- Describe anything the agent got wrong or that required human review -->

---

## Test Generation (SF7)

> Document how you used AI to help generate or improve tests.

| Edge Case | Prompt Used | AI-Suggested Test | Did It Pass? | Your Reasoning |
|-----------|-------------|-------------------|--------------|----------------|
| Negative number | "Generate pytest cases for edge case inputs like negative numbers for parse_guess" | `test_parse_negative_number` — checks `parse_guess("-5")` returns `(True, -5, None)` | Yes | Negative input should still parse as an int so the game can reject it with a normal hint |
| Decimal string | "Add a test for decimal input like 42.9" | `test_parse_decimal_string` — checks it truncates to 42 | Yes | Users might type decimals; the parser should handle it without crashing |
| Empty / invalid input | "Add tests for empty string and non-numeric input" | `test_parse_empty_input`, `test_parse_invalid_input` | Yes | These are the most common bad inputs in a text box |
| Very large number | "Add a test for an extremely large guess value" | `test_parse_very_large_number` — checks `parse_guess("999999")` | Yes | Makes sure int conversion does not break on big values |

---

## Linting & Style (SF9)

> Document your use of AI for linting or code style improvements.

**Prompt used:**

```
Add docstrings to every function in logic_utils.py and check the file for PEP 8 style issues.
```

**Linting output before:**

```
No major PEP 8 violations found. Functions lacked docstrings.
```

**Changes applied:**

Added short docstrings to `get_range_for_difficulty`, `parse_guess`, `check_guess`, and `update_score`. Kept function names and spacing as-is since they already followed normal Python conventions.

---

## Model Comparison (SF11)

> Compare two AI models on the same task.

**Task given to both models:**

<!-- Describe what you asked each model to do -->

| | Model A | Model B |
|-|---------|---------|
| **Model name** | | |
| **Response summary** | | |
| **More Pythonic?** | | |
| **Clearer explanation?** | | |

**Which did you prefer and why?**

<!-- Your conclusion -->
