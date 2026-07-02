"""
Terminal Wordle Clone

Author: Gopika Nair

A simple Wordle game written in Python.
The player has six attempts to guess a randomly selected
five-letter word using Wordle-style feedback.
"""

import random


# Generate feedback for the player's guess
def get_feedback(word,answer):
      modifiable_copy = list(answer)
      feedback = ["⬜"] * 5
      for index,(char1,char2) in enumerate(zip(word,answer)):  # First Pass : mark letters in the correct position (green)
             if char1 == char2 :
                          feedback[index] = "🟩"
                          modifiable_copy[index] = "*"
                          continue

      for index,(char1,char2) in enumerate(zip(word,answer)):  # Second pass: mark correct letters in the wrong position (orange)
             if char1 in modifiable_copy :
                     feedback[index] = "🟨"
                     position = modifiable_copy.index(char1)
                     modifiable_copy[position] = "*"
      return feedback

# Main game loop      
word_list = ["apple","grape","house","chair","plant","floor","brick","cream","dream"]
answer = random.choice(word_list)
print("Welcome to wordle! ")
print("Guess the secret 5-letter word in 6 attempts.")
attempts = 1
game_running = True
while game_running :
    guess = input("Enter your 5-letter word guess : ").lower()
    if len(guess) != 5 :
          print("Please enter a valid 5-letter guess : ")
          continue
    elif guess == answer :
         print("Guess",attempts,":",guess)
         feedback = ("🟩 ") * 5
         print("".join(feedback))
         print("You won in",attempts,"out of 6 attempts")
         game_running = False
    else:
            print("Guess",attempts,":",guess)
            attempts += 1
            feedback = get_feedback(guess,answer)
            print(" ".join(feedback))
    if attempts == 7 :
          print("Game Over!")
          print("The word was :",answer)
          break
    




        
    
   


