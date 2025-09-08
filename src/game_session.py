class GameSession:
    def __init__(self, word, max_attempts=6):
        self.word = word.lower()
        self.guessed_letters = set()
        self.incorrect_guesses = set()
        self.max_attempts = max_attempts
        self.status = 'playing'  # 'won', 'lost', 'playing'

    def guess(self, letter):
        if not letter.isalpha() or len(letter) != 1:
            return 'Invalid input. Please enter a single letter.'
        letter = letter.lower()
        if letter in self.guessed_letters or letter in self.incorrect_guesses:
            return 'You already guessed that letter. Try again.'
        if letter in self.word:
            self.guessed_letters.add(letter)
            if all(l in self.guessed_letters for l in set(self.word)):
                self.status = 'won'
                return 'Correct! You won!'
            return 'Correct!'
        else:
            self.incorrect_guesses.add(letter)
            if len(self.incorrect_guesses) >= self.max_attempts:
                self.status = 'lost'
                return f'Incorrect! You lost. The word was: {self.word}'
            return 'Incorrect!'

    def display_word(self):
        return ' '.join([l if l in self.guessed_letters else '_' for l in self.word])

    def remaining_attempts(self):
        return self.max_attempts - len(self.incorrect_guesses)
