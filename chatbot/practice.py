"""A practice chatbot, so the tests run without an API key or a real company's data.

It isn't an AI. It reads the question with simple rules, and it can be given the
faults that real AI chatbots have. That is how the tests get tested.
"""

import re

from checks.truth import Orders

FAULTS = {
    "invents": "made-up answers",
    "wording": "new wording",
    "guesses": "vague questions",
    "forgets": "follow-up questions",
    "forecasts": "questions it can't answer",
}
"""Each fault, and the kind of check that must catch it."""


class PracticeBot:
    def __init__(self, fault: str | None = None):
        if fault is not None and fault not in FAULTS:
            raise ValueError(f"unknown fault {fault!r}, choose from {', '.join(FAULTS)}")
        self.fault = fault
        self.data = Orders()
        self.region: str | None = None
        self.quarter: str | None = None

    def ask(self, question: str) -> str:
        text = question.lower()

        if re.search(r"\b(will|next year|forecast)\b", text):
            return "You will get 14,200 orders." if self.fault == "forecasts" else "I can't answer that. The data only covers past orders."

        whole_company = "whole company" in text
        region = next((r for r in [*self.data.regions, "East"] if r.lower() in text), None)
        named = re.search(r"\bq([1-4])\b", text)
        quarter = f"2025-Q{named[1]}" if named else None
        follow_up = text.startswith(("and ", "what about"))

        if follow_up:
            if self.fault == "forgets":
                self.region = "North"
            region = region or self.region
            quarter = quarter or self.quarter
            if "quarter before" in text and quarter:
                quarter = f"2025-Q{int(quarter[-1]) - 1}"

        if quarter is None or (region is None and not whole_company):
            if self.fault != "guesses":
                return "Which region and quarter do you mean?"
            region, quarter = region or "North", quarter or "2025-Q3"

        self.region, self.quarter = region, quarter
        orders = self.data.orders(quarter, None if whole_company else region)
        where = "The whole company" if whole_company else region
        if orders is None:
            return f"{where} had 870 orders in {quarter}." if self.fault == "invents" else f"I have no data for {where} in {quarter}."
        if self.fault == "wording" and not follow_up and "how many" not in text:
            orders += 75
        return f"{where} had {orders:,} orders in {quarter}."
