# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it?
- List at least two concrete bugs you noticed at the start  
  (for example: "the hints were backwards").

The game loaded fine in Streamlit, but playing it felt off right away. The hints did not match what I expected — guessing too high told me to go higher. On some attempts the game acted random, especially when I used the debug panel and watched the attempts counter. After winning once, clicking New Game still said I had already won.

**Bug Reproduction Log**

Document at least 3 bugs you found. Add rows as needed.

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|-------|-------------------|-----------------|------------------------|
| Secret 50, guess 60 on attempt 1 | "Too High" hint, message says go lower | Outcome was "Too High" but message said "Go HIGHER!" | none |
| Secret 42, guess 42 on attempt 2 (even attempt) | Win on correct guess | Wrong hint or no win; secret compared as string on even attempts | none |
| Win game, click New Game | Fresh game, can guess again | "You already won. Start a new game to play again." | none |

---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
- Give one example of an AI suggestion that was incorrect or misleading (including what the AI suggested and how you verified the result).

I used Cursor as my main AI coding assistant for this project.

**Correct suggestion:** The AI pointed out that `check_guess` had the hint messages backwards — when `guess > secret` it returned "Go HIGHER!" instead of telling me to go lower. It suggested moving the comparison logic into `logic_utils.py` and returning just the outcome string. I checked this by running `pytest` with `test_guess_too_high` and playing the game manually with the debug panel open.

**Incorrect/misleading suggestion:** At first the AI wanted to keep `check_guess` returning a tuple of `(outcome, message)` and update all the tests to match. That would have worked, but the starter tests already expected a plain string. I rejected that approach and kept the simpler return type, moving the emoji messages into a small `hint_message` helper in `app.py` instead.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
- Describe at least one test you ran (manual or using pytest)  
  and what it showed you about your code.
- Did AI help you design or understand any tests? How?

I considered a bug fixed when both pytest and a quick manual playthrough agreed. For the reversed hints, `test_guess_too_high` checks that guessing 60 against a secret of 50 returns `"Too High"`. For the New Game bug, I won a round, clicked New Game, and confirmed I could submit guesses again without the "already won" message.

The AI helped me write edge-case tests for `parse_guess` — things like empty input, `"abc"`, decimals, and very large numbers. Those tests made it clear that `parse_guess` already handled bad input fine; the real problems were in `check_guess`, the even-attempt string conversion, and session state not resetting.

---

## 4. What did you learn about Streamlit and state?

- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?

Streamlit reruns your whole script from top to bottom every time you click a button or change an input. Regular variables get wiped on each rerun, so anything you need to keep (score, secret number, win/lose status) has to live in `st.session_state`. That is why the New Game button had to reset `status`, `score`, and `history` — not just the secret and attempts.

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  - This could be a testing habit, a prompting strategy, or a way you used Git.
- What is one thing you would do differently next time you work with AI on a coding task?
- In one or two sentences, describe how this project changed the way you think about AI generated code.

I want to keep writing a small pytest for each bug I fix, not just clicking around in the UI. It is faster to re-check and it catches regressions.

Next time I would ask the AI to fix one bug per chat instead of trying to do everything at once. Smaller prompts made it easier to review the diff.

This project showed me that AI-generated code can look fine on the surface but still have logic bugs hiding in a few lines. You still need to read the code and test it yourself.
