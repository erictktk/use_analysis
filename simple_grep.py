## global re print

import re
from dataclasses import dataclass
from typing import List, Optional
## from 3.7+, backported 3.6

import bad_strings

BAD_PATTERNS = [
    # Derived state misuse (setState in effect body)
    re.compile(r"useEffect\(\s*\(\s*.*set\w+\("),

    # Stale closure (empty deps)
    re.compile(r"useEffect\([^)]*\[\s*\]\s*\)"),

    # Async misuse
    re.compile(r"useEffect\s*\(\s*async"),

    # Conditional hook call
    re.compile(r"if\s*\(.*\)\s*{\s*useEffect"),
]


@dataclass
class Suggestion:
    something = "hey!"

@dataclass
class Finding:
    rule_id: str
    message: str
    suggestions: Optional[List[Suggestion]] = None



def is_bad_simple(snippet: str) -> bool:
    """Return True if the snippet matches any known bad useEffect pattern."""
    for pat in BAD_PATTERNS:
        if pat.search(snippet):
            return True
    return False

# Example
print(is_bad_simple('useEffect(() => { setIsAdult(age >= 18); }, [age]);'))  # True
print(is_bad_simple(bad_strings.bad3))

### good string
print(is_bad_simple('const fullName = useMemo(() => first + " " + last, [first, last]);'))  # False