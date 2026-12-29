import os

import pytest

from chatbot.http import HttpBot
from chatbot.practice import FAULTS, PracticeBot


def pytest_addoption(parser):
    parser.addoption("--fault", choices=sorted(FAULTS), help="give the practice chatbot this fault")


@pytest.fixture
def new_chat(request):
    """Starts a fresh conversation. Set CHATBOT_URL to test a real chatbot."""
    url = os.environ.get("CHATBOT_URL")
    return (lambda: HttpBot(url)) if url else (lambda: PracticeBot(request.config.getoption("--fault")))
