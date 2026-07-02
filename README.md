# Python Wordle Clone

A terminal-based Wordle game built in Python.

The game randomly selects a five-letter word, and the player has six attempts to guess it. After each guess, feedback is provided using Wordle-style colored squares.

## Features

- 🎲 Randomly selects a word from a predefined list
- 🟩 Green squares for correct letters in the correct position
- 🟨 Yellow squares for correct letters in the wrong position
- ⬜ White squares for incorrect letters
- 🔁 Correct handling of repeated letters
- ✅ Input validation for 5-letter words
- 🎯 Six-attempt gameplay

## Technologies Used

- Python 3
- Built-in `random` module

## How to Run

1. Clone this repository:

```bash
git clone <repository-url>
```

2. Navigate to the project folder:

```bash
cd python-wordle-clone
```

3. Run the game:

```bash
python wordle.py
```

## Example

```
Welcome to Wordle!

Guess 1: house
⬜ 🟨 ⬜ 🟩 ⬜

Guess 2: grape
🟨 ⬜ 🟩 ⬜ 🟨

Guess 3: apple
🟩 🟩 🟩 🟩 🟩

You won in 3 out of 6 attempts!
```

## What I Learned

While building this project, I learned how to:

- Work with strings and lists
- Use loops and functions effectively
- Design and debug algorithms
- Handle repeated-letter edge cases
- Organize code into reusable functions

## Future Improvements

- Load words from a text file
- Validate guesses against a dictionary
- Add a "Play Again" option
- Expand the word list
- Create a graphical user interface (GUI)

## Author

**Gopika Nair**