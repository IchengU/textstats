import pytest

from textstats.stats import count_chars, word_frequencies


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello world", 10),
        ("  a\tb\nc  ", 3),
        ("", 0),
    ],
)
def test_count_chars(text: str, expected: int) -> None:
    assert count_chars(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("The cat and the CAT", {"the": 2, "cat": 2, "and": 1}),
        ("cat, dog. cat!", {"cat": 2, "dog": 1}),
    ],
)
def test_word_frequencies(text: str, expected: dict[str, int]) -> None:
    assert word_frequencies(text) == expected
