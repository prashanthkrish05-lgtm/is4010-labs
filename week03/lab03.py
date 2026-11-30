"""Mad Lib and number guessing exercises."""

import random


def generate_mad_lib(adjective, noun, verb):
    """Return a short story containing each supplied word."""
    return f"The {adjective} {noun} likes to {verb}."


def guessing_game():
    """Ask for guesses until the randomly selected number is found."""
    secret = random.randint(1, 100)
    while True:
        guess = int(input("Guess a number from 1 to 100: "))
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print("Correct! You guessed it!")
            return
