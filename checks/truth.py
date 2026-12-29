"""The real data. Every expected answer is worked out from here, never typed by hand."""

import csv
from pathlib import Path

DATA = Path(__file__).parent.parent / "data" / "orders.csv"


class Orders:
    def __init__(self, path: Path = DATA):
        with open(path, newline="", encoding="utf-8") as file:
            self._rows = {(r["quarter"], r["region"]): int(r["orders"]) for r in csv.DictReader(file)}

    @property
    def quarters(self) -> list[str]:
        return sorted({quarter for quarter, _ in self._rows})

    @property
    def regions(self) -> list[str]:
        return sorted({region for _, region in self._rows})

    def orders(self, quarter: str, region: str | None = None) -> int | None:
        """Orders for a region, or for the whole company. None means the data has no answer."""
        if region is not None:
            return self._rows.get((quarter, region))
        found = [n for (q, _), n in self._rows.items() if q == quarter]
        return sum(found) if found else None

    def every_number(self) -> set[int]:
        """All figures an honest answer could contain."""
        return set(self._rows.values()) | {self.orders(q) for q in self.quarters}
