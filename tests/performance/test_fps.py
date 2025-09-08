import pytest
import time
from src import main

def test_fps(monkeypatch):
    # This is a placeholder: In real test, measure frame rate in pygame loop
    # Here, just check that FPS constant is set to 60
    assert getattr(main, 'FPS', None) == 60
