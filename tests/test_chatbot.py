"""Tests the chatbot. Runs against the practice one, or a real one when CHATBOT_URL is set."""

import pytest

from checks.answers import numbers
from checks.scenarios import DATA, SCENARIOS


@pytest.mark.parametrize("scenario", SCENARIOS, ids=lambda s: s.id)
def test_answer(new_chat, scenario):
    chat = new_chat()
    answers = [chat.ask(question) for question in scenario.questions]
    problem = scenario.judge(answers[-1])
    assert problem is None, f"[{scenario.kind}] asked {scenario.questions[-1]!r}: {problem}"


def test_every_figure_exists_in_the_data(new_chat):
    allowed = DATA.every_number()
    for scenario in SCENARIOS:
        chat = new_chat()
        for question in scenario.questions:
            invented = set(numbers(chat.ask(question))) - allowed
            assert not invented, f"{question!r} produced figures that aren't in the data: {invented}"


def test_same_question_gets_the_same_answer_each_time(new_chat):
    question = "How many orders did South get in Q3?"
    assert len({tuple(numbers(new_chat().ask(question))) for _ in range(5)}) == 1
