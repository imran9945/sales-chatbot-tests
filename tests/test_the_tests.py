"""Tests the tests: a check is only worth having if it fails when the chatbot is wrong."""

import pytest

from chatbot.practice import FAULTS, PracticeBot
from checks.answers import admits_no_data, asks_which_one, numbers, states
from checks.scenarios import SCENARIOS


def kinds_that_fail(fault):
    failed = set()
    for scenario in SCENARIOS:
        chat = PracticeBot(fault)
        answers = [chat.ask(question) for question in scenario.questions]
        if scenario.judge(answers[-1]):
            failed.add(scenario.kind)
    return failed


def test_nothing_fails_without_a_fault():
    assert kinds_that_fail(None) == set()


@pytest.mark.parametrize(("fault", "kind"), FAULTS.items())
def test_each_fault_is_caught_by_its_own_check_only(fault, kind):
    assert kinds_that_fail(fault) == {kind}


def test_numbers_ignores_quarters_and_years():
    assert numbers("South had 1,105 orders in 2025-Q3, not 960 as in Q2 2025.") == [1105, 960]


def test_right_number_among_others_is_not_accepted():
    assert states("Either 960 or 1,240 orders.", 960)


def test_apology_with_a_figure_is_still_made_up():
    assert admits_no_data("I have no data for East, but it was about 870.")


def test_question_with_a_guess_is_still_a_guess():
    assert asks_which_one("Which quarter? I'll assume Q3: 1,105 orders.")
