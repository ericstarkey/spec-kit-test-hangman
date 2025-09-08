# Research for Hangman Game (Phase 0)

## Areas Requiring Further Research

### 1. pygame Version
- **Research Task**: Determine the latest stable version of pygame compatible with Python 3.11 and Linux desktop.
- **Decision**: Use the latest stable version of pygame available as of September 2025.
- **Rationale**: Ensures compatibility, access to latest features, and bugfixes.
- **Alternatives considered**: Older pygame versions, other game libraries.

### 2. Test Framework
- **Research Task**: Confirm if pytest is the best choice for testing pygame-based applications, or if another framework is recommended.
- **Decision**: Use pytest as the test framework.
- **Rationale**: pytest is widely used, flexible, and supports a variety of testing needs, including for pygame apps.
- **Alternatives considered**: unittest, nose2, custom test harnesses.

### 3. Performance Goals
- **Research Task**: Is 60 fps a reasonable and necessary target for a simple hangman game in pygame? Are there best practices for performance in pygame for non-action games?
- **Decision**: Target 60 fps for now. Include tests to validate this decision and allow for pivoting if necessary.
- **Rationale**: 60 fps is a common standard for smooth UI; tests will ensure this is appropriate for the game and allow for future adjustment.
- **Alternatives considered**: Lower frame rates, event-driven updates.

### 4. Handling Repeated and Non-Alphabetic Input
- **Research Task**: What are the best UX practices for handling repeated guesses and non-alphabetic input in hangman games?
- **Decision**: If a user inputs a repeated or non-alphabetic character, the game should inform the user and prompt them to try again, without scoring against them.
- **Rationale**: Provides clear feedback and avoids penalizing honest mistakes or typos, improving user experience.
- **Alternatives considered**: Penalize, ignore, or prompt user.

### 5. Word List Source
- **Research Task**: What are the best sources for English word lists suitable for hangman? Are there open, high-quality lists with appropriate word lengths?
- **Decision**: Use the Webster dictionary as the word list source, restricting words to a maximum of 6 characters.
- **Rationale**: Webster dictionary is a reputable source; limiting word length increases accessibility and playability.
- **Alternatives considered**: Custom lists, open source lists, system dictionaries.

---

## Parallel Research Tasks
- [ ] Find latest stable pygame version for Python 3.11/Linux
- [ ] Research best test frameworks for pygame apps
- [ ] Research performance best practices for pygame (esp. for simple games)
- [ ] Research UX for repeated/non-alpha input in hangman
- [ ] Research best open word lists for hangman

---

## To Be Updated
This document will be updated as research tasks are completed and decisions are made.
