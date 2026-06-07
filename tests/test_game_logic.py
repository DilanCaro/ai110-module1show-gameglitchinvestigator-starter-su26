from logic_utils import check_guess, parse_guess, update_score


def test_winning_guess():
    result = check_guess(50, 50)
    assert result == "Win"


def test_guess_too_high():
    result = check_guess(60, 50)
    assert result == "Too High"


def test_guess_too_low():
    result = check_guess(40, 50)
    assert result == "Too Low"


def test_wrong_guess_loses_points():
    score = update_score(100, "Too High", 1)
    assert score == 95


def test_win_adds_points():
    score = update_score(0, "Win", 1)
    assert score == 80


def test_parse_negative_number():
    ok, value, err = parse_guess("-5")
    assert ok is True
    assert value == -5
    assert err is None


def test_parse_decimal_string():
    ok, value, err = parse_guess("42.9")
    assert ok is True
    assert value == 42
    assert err is None


def test_parse_empty_input():
    ok, value, err = parse_guess("")
    assert ok is False
    assert value is None
    assert err == "Enter a guess."


def test_parse_invalid_input():
    ok, value, err = parse_guess("abc")
    assert ok is False
    assert value is None
    assert err == "That is not a number."


def test_parse_very_large_number():
    ok, value, err = parse_guess("999999")
    assert ok is True
    assert value == 999999
    assert err is None
