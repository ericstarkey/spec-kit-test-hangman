from src.game_session import GameSession

def test_display_word():
    session = GameSession('apple')
    assert session.display_word() == '_ _ _ _ _'
    session.guess('a')
    assert session.display_word() == 'a _ _ _ _'

def test_remaining_attempts():
    session = GameSession('apple', max_attempts=3)
    session.guess('b')
    assert session.remaining_attempts() == 2
