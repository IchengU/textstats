import re


def count_chars(text: str) -> int:
    """统计非空白字符的个数。"""
    return sum(1 for ch in text if not ch.isspace())


def word_frequencies(text: str) -> dict[str, int]:
    """统计每个单词出现的次数，大小写不敏感。"""
    words = re.findall(r"[a-zA-Z]+", text.lower())
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies
