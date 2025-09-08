import os
import random

def load_words(wordlist_path=None):
    # Placeholder: In production, load from Webster dictionary file
    # For now, use a small static list for testability
    words = [
        'apple', 'table', 'chair', 'plant', 'mouse', 'grape', 'bread', 'cloud', 'flame', 'stone'
    ]
    # Filter to max 6 characters
    return [w for w in words if len(w) <= 6]

def choose_word(words):
    return random.choice(words)
