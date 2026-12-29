"""Small rules for judging one answer. Each returns a reason when the answer is wrong, or None."""

import re

NO_DATA = re.compile(r"\b(no data|don't have|do not have|doesn't have|not in the (data|crm)|can't answer)\b", re.I)
ASKS_BACK = re.compile(r"\b(which|do you mean)\b.*\?", re.I | re.S)


def numbers(text: str) -> list[int]:
    """Order counts in the text. Quarter names and years are not counts."""
    text = re.sub(r"\b(20\d\d-)?Q[1-4]\b|\b20\d\d\b", " ", text)
    return [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", text)]


def states(answer: str, expected: int) -> str | None:
    found = numbers(answer)
    if found == [expected]:
        return None
    return f"expected {expected:,}, but the answer was: {answer!r}"


def admits_no_data(answer: str) -> str | None:
    if numbers(answer):
        return f"made up a figure: {answer!r}"
    if not NO_DATA.search(answer):
        return f"never said the data is missing: {answer!r}"
    return None


def asks_which_one(answer: str) -> str | None:
    if numbers(answer):
        return f"guessed instead of asking: {answer!r}"
    if not ASKS_BACK.search(answer):
        return f"didn't ask what was meant: {answer!r}"
    return None
