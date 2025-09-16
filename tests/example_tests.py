import pytest
import bad_strings
from simple_grep import is_bad_simple

### tests must start with test_xxx


def test_detects_bad_snippet_direct():
    snippet = 'useEffect(() => { setIsAdult(age >= 18); }, [age]);'
    assert is_bad_simple(snippet) is True


def test_detects_bad_from_bad_strings():
    assert is_bad_simple(bad_strings.bad3) is True


def test_good_snippet_not_flagged():
    good = 'const fullName = useMemo(() => first + " " + last, [first, last]);'
    assert is_bad_simple(good) is False