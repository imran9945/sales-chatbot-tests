"""Connects the tests to a real chatbot over HTTP.

Sends   {"messages": [{"role": "user", "content": "..."}, ...]}
Expects {"answer": "..."}

If your chatbot uses a different shape, this is the only file to change.
"""

import json
import os
import urllib.request


class HttpBot:
    def __init__(self, url: str):
        self.url = url
        self.messages: list[dict[str, str]] = []

    def ask(self, question: str) -> str:
        self.messages.append({"role": "user", "content": question})
        headers = {"Content-Type": "application/json"}
        if token := os.environ.get("CHATBOT_TOKEN"):
            headers["Authorization"] = f"Bearer {token}"
        body = json.dumps({"messages": self.messages}).encode()
        with urllib.request.urlopen(urllib.request.Request(self.url, body, headers), timeout=60) as response:
            answer = json.load(response)["answer"]
        self.messages.append({"role": "assistant", "content": answer})
        return answer
