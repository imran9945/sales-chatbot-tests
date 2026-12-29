from typing import Protocol


class Chatbot(Protocol):
    def ask(self, question: str) -> str:
        """Answers the question, remembering what was asked before it."""
        ...
