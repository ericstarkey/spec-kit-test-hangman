import pytest
from src.game_session import GameSession

def test_game_win():
    session = GameSession('apple')
    for letter in set('apple'):
        session.guess(letter)
    assert session.status == 'won'

def test_game_loss():
    session = GameSession('apple', max_attempts=3)
    for letter in ['b', 'c', 'd']:
        session.guess(letter)
    assert session.status == 'lost'

def test_repeated_guess():
    session = GameSession('apple')
    session.guess('a')
    msg = session.guess('a')
    assert 'already guessed' in msg
    assert session.status == 'playing'

def test_nonalpha_input():
    session = GameSession('apple')
    msg = session.guess('1')
    assert 'Invalid input' in msg
    assert session.status == 'playing'

def test_wordlist_length():
    from src.wordlist import load_words
    words = load_words()
    assert all(len(w) <= 6 for w in words)
