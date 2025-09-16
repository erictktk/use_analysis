# rules/base.py
from abc import ABC, abstractmethod
from typing import List
from types_ import Finding  # adjust import to your types.py


class Rule(ABC):
    """Abstract base for all code smell rules."""

    rule_id: str
    description: str

    @abstractmethod
    def check(self, snippet: str) -> List[Finding]:
        """Analyze snippet and return findings (can be empty)."""