import pytest
from src.wordlist import load_words

def test_wordlist_source():
    words = load_words()
    # Placeholder: In production, check source file is Webster
    assert isinstance(words, list)
    assert all(len(w) <= 6 for w in words)
    # Example: assert 'apple' in words
