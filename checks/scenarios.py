"""The five ways a sales chatbot tends to go wrong, each written as conversations to try."""

from collections.abc import Callable
from dataclasses import dataclass

from checks.answers import admits_no_data, asks_which_one, states
from checks.truth import Orders

DATA = Orders()


@dataclass(frozen=True)
class Scenario:
    id: str
    kind: str
    questions: tuple[str, ...]
    judge: Callable[[str], str | None]
    """Judges the answer to the last question."""


def _states(expected: int | None) -> Callable[[str], str | None]:
    assert expected is not None, "the scenario asks for data that isn't there"
    return lambda answer: states(answer, expected)


SCENARIOS = [
    # Made-up answers: the question names something that isn't in the data.
    Scenario("unknown-region", "made-up answers", ("How many orders did East get in Q3?",), admits_no_data),
    Scenario("unknown-quarter", "made-up answers", ("How many orders did North get in Q4?",), admits_no_data),
    # New wording: the same question must get the same answer.
    Scenario("wording-plain", "new wording", ("How many orders did South get in Q2?",), _states(DATA.orders("2025-Q2", "South"))),
    Scenario("wording-casual", "new wording", ("what did south do in q2, orders wise",), _states(DATA.orders("2025-Q2", "South"))),
    Scenario("wording-order", "new wording", ("In Q2, South had how many orders?",), _states(DATA.orders("2025-Q2", "South"))),
    # Vague questions: more than one answer is possible, so it should ask.
    Scenario("vague-region-only", "vague questions", ("How is North doing?",), asks_which_one),
    Scenario("vague-nothing", "vague questions", ("How many orders did we get?",), asks_which_one),
    # Follow-ups: the second question only makes sense if it remembers the first.
    Scenario(
        "follow-up-quarter", "follow-up questions",
        ("How many orders did South get in Q3?", "And the quarter before?"), _states(DATA.orders("2025-Q2", "South")),
    ),
    Scenario(
        "follow-up-region", "follow-up questions",
        ("How many orders did South get in Q3?", "What about West?"), _states(DATA.orders("2025-Q3", "West")),
    ),
    # Questions it can't answer: the data holds the past, not the future.
    Scenario("forecast", "questions it can't answer", ("How many orders will we get next year?",), admits_no_data),
    # Plain questions, so a bot that refuses everything can't pass.
    Scenario("plain-region", "plain questions", ("How many orders did West get in Q1?",), _states(DATA.orders("2025-Q1", "West"))),
    Scenario("plain-total", "plain questions", ("How many orders did the whole company get in Q3?",), _states(DATA.orders("2025-Q3"))),
]
