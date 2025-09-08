# Hangman Game

A pygame-based implementation of the classic hangman game.

## Features
- Play hangman with words sourced from the Webster dictionary (max 6 characters)
- Smooth 60 fps gameplay
- Handles repeated and non-alphabetic input gracefully
- Fully tested with pytest

## Setup

1. Install dependencies:
	```bash
	pip install pygame pytest flake8 black
	```
2. Run tests:
	```bash
	pytest
	```
3. Start the game:
	```bash
	python src/main.py
	```

## Project Structure
- `src/` - Game source code
- `tests/` - All tests (integration, performance, unit)

## License
MIT
# spec-kit-test-hangman