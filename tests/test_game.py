import pytest
from hangman import Hangman

def test_correct_guess():
    game = Hangman(["hello"])
    game.word = "hello" #check for testing
    game.guessed_letters = set() #reset state
    result = game.guess("h")
    print(f"Guessing 'h' result: {result} ")
    assert result == "Correct"
    assert "h" in game.guessed_letters
    assert game.get_display_word(). startswith("h")
    print("test_correct_guess passed!\n")

def test_incorrect_guess():
    game = Hangman(["world"])
    game.word = "world"
    starting_attempts = game.attempts_left
    result = game.guess("z")
    print(f"Guessing 'z' result: {result}")
    assert result == "Incorrect"
    assert game.attempts_left == starting_attempts - 1
    print("test_incorrect_guess passed !\n")

def test_win_conditions():
    game = Hangman(["hi"])
    game.word = "hi"
    game.guess("h")
    game.guess("i")
    assert game.is_won()
    assert not game.is_lost()
    print("test_win_conditions passed !\n")

def test_loss_condition():
    game = Hangman(["no"], max_attempts=2)
    game.word = "no"
    game.guess("x")
    game.guess("y")
    assert game.is_lost()
    assert not game.is_won()
    print("test_loss_condition passed !\n")