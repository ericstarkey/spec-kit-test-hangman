# Tasks: Hangman Game

**Input**: Design documents from `/specs/001-feature-description-create/`
**Prerequisites**: plan.md (required), research.md

## Execution Flow (main)
```
1. Load plan.md from feature directory
2. Load research.md for technical decisions
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: integration tests, performance tests
   → Core: game logic, UI, word list
   → Polish: unit tests, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness
9. Return: SUCCESS (tasks ready for execution)
```

## Phase 3.1: Setup
- [x] T001 Create project structure in `src/` and `tests/` per plan.md
- [x] T002 Initialize Python project with pygame (latest stable) and pytest dependencies
- [x] T003 [P] Configure linting and formatting tools (e.g., flake8, black)

## Phase 3.2: Tests First (TDD)
- [x] T004 [P] Write integration test for a complete game win scenario in `tests/integration/test_game_win.py`
- [x] T005 [P] Write integration test for a complete game loss scenario in `tests/integration/test_game_loss.py`
- [x] T006 [P] Write test for repeated guess handling in `tests/integration/test_repeated_guess.py`
- [x] T007 [P] Write test for non-alphabetic input handling in `tests/integration/test_nonalpha_input.py`
- [x] T008 [P] Write performance test to validate 60 fps in `tests/performance/test_fps.py`
- [x] T009 [P] Write test to validate word list is sourced from Webster and max 6 characters in `tests/unit/test_wordlist.py`

## Phase 3.3: Core Implementation
- [x] T010 Implement game session logic in `src/game_session.py`
- [x] T011 Implement word list loader from Webster dictionary in `src/wordlist.py`
- [x] T012 Implement main game loop and UI in `src/main.py` using pygame
- [x] T013 Integrate repeated and non-alphabetic input handling in `src/game_session.py`

## Phase 3.4: Polish
- [x] T014 [P] Add unit tests for all core modules in `tests/unit/`
- [x] T015 [P] Add documentation and usage instructions in `README.md`
- [x] T016 [P] Add code comments and docstrings throughout codebase

## Parallel Execution Guidance
- Tasks marked [P] can be executed in parallel (different files, no dependencies)
- Example: T003, T004, T005, T006, T007, T008, T009, T014, T015, T016 can be run in parallel after setup

## Dependency Notes
- Setup tasks (T001-T003) must be completed before any tests or implementation
- Tests (T004-T009) must be written and fail before core implementation (T010-T013)
- Core implementation must be complete before polish tasks

---
