from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Suggestion:
    something = "hey!"
    description: str


@dataclass
class Finding:
    rule_id: str
    message: str
    severity: str
    suggestions: Optional[List[Suggestion]] = None

