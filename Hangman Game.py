import random

def hangman():
    words = ["python", "hangman", "program", "code", "debug"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print("🎮 Welcome to Hangman!")
    
    while attempts > 0 and "_" in guessed:
        print("\nWord:", " ".join(guessed))
        print("Attempts left:", attempts)
        print("Used letters:", ", ".join(used_letters))
        
        guess = input("Guess a letter: ").lower()
        if not guess.isalpha() or len(guess) != 1:
            print("⚠️ Please enter a single letter.")
            continue
        
        if guess in used_letters:
            print("❗ You've already guessed that letter.")
            continue

        used_letters.append(guess)

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
            print("✅ Correct!")
        else:
            attempts -= 1
            print("❌ Incorrect!")

    if "_" not in guessed:
        print("🎉 You won! The word was:", word)
    else:
        print("💀 You lost! The word was:", word)

if __name__ == "__main__":
    hangman()
