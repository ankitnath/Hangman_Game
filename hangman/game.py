import random

class Hangman:

    def __init__(self,word_list,max_attempts=6):
        self.word = random.choice(word_list).lower()
        self.word_list = word_list
        self.guessed_letters = set()
        self.max_attempts = max_attempts
        self.attempts_left = max_attempts

    def guess(self,letter):
        letter = letter.lower()
        if letter in self.guessed_letters:
            return "Already Guessed"
        self.guessed_letters.add(letter)
        if letter not in self.word:
            self.attempts_left -= 1
            return "Incorrect"
        return "Correct"

    def get_display_word(self):
        return ' '.join([m if m in self.guessed_letters else '_' for m in self.word])

    def is_won(self):
        return all([m in self.guessed_letters for m in self.word])

    def is_lost(self):
        return self.attempts_left <= 0
