# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

- [x] Describe the game's purpose.
- [x] Detail which bugs you found.
- [x] Explain what fixes you applied.

This is a number guessing game built with Streamlit. You pick a difficulty, guess a number in the given range, and try to find the secret before you run out of attempts.

**Bugs found:** reversed hint messages, secret converted to a string on even attempts (making wins feel random), and New Game not resetting `status`/`score`/`history`.

**Fixes applied:** moved game logic into `logic_utils.py`, fixed `check_guess` comparisons, removed the even-attempt `str()` conversion, reset all session state keys on New Game, and added pytest tests to verify the fixes.

## 📸 Demo Walkthrough

Describe your fixed game in numbered steps so a reader can follow along without watching a video:

1. User opens the app on Normal difficulty (range 1–100, 8 attempts).
2. User enters a guess of 40 → game shows "Too Low" and "📈 Go HIGHER!"
3. User enters 70 → game shows "Too High" and "📉 Go LOWER!"
4. Score goes down by 5 on each wrong guess.
5. User enters the correct secret number → balloons, win message, final score shown.
6. User clicks New Game → attempts, score, and status reset; a new secret is picked and the user can play again.

**Screenshot** *(optional)*: <!-- Insert a screenshot of your fixed, winning game here -->

## 🧪 Test Results

```
============================= test session starts ==============================
platform darwin -- Python 3.9.6, pytest-8.4.2, pluggy-1.6.0
rootdir: ai110-module1show-gameglitchinvestigator-starter-su26
collected 10 items

tests/test_game_logic.py::test_winning_guess PASSED                      [ 10%]
tests/test_game_logic.py::test_guess_too_high PASSED                     [ 20%]
tests/test_game_logic.py::test_guess_too_low PASSED                      [ 30%]
tests/test_game_logic.py::test_wrong_guess_loses_points PASSED           [ 40%]
tests/test_game_logic.py::test_win_adds_points PASSED                    [ 50%]
tests/test_game_logic.py::test_parse_negative_number PASSED              [ 60%]
tests/test_game_logic.py::test_parse_decimal_string PASSED               [ 70%]
tests/test_game_logic.py::test_parse_empty_input PASSED                  [ 80%]
tests/test_game_logic.py::test_parse_invalid_input PASSED                [ 90%]
tests/test_game_logic.py::test_parse_very_large_number PASSED            [100%]

============================== 10 passed in 0.02s ==============================
```

## 🚀 Stretch Features

- [x] Challenge 1: edge-case pytest tests for `parse_guess` (negative, decimal, empty, invalid, large values)
- [x] Challenge 3: docstrings added to all functions in `logic_utils.py`
