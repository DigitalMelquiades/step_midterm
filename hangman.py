import random
wordlist = [
    'cipher', 'encryption', 'decryption', 'cryptography', 'steganography',
    'algorithm','recursion','paradox','matrix','binary',
    'labyrinth','parchment','solitude','consciousness','metamorphosis',
    'oblivion','apotheosis','ephemeral','silhouette','reduction',
    'fortune','forsooth','farewell','therefore','mirror',
    'dream','memory','eden','time','circle',
    'direction','language','desire','abyss','delight',
    'library','digital','sonnet','manuscript','silence',
    'illusion','vivid','ancient','flourish','comprehend',
    'dignity','gallantry','repent','remorse','miserable',
    'fable','humble','environment','major','minor',
    'pride','greed','envy','gluttony','wrath',
    'sloth','wisdom','faith','shadow',
    'dawn','prologue','epilogue','myth','folklore',
    'kingdom','crown','throne','knight','oracle',
    'prophecy','prophet','destiny','sorrow','mystery',
    'virtue','promise','redemption','eternity','justice',
    'malware','boolean','symphony','vulnerability','enumeration',
    'permutation','iteration','artificial','mathematics','literature',
    'entropy','cybernetics','labyrinthine','alchemy','sovereign',
    'catharsis','transcend','celestial','enigma','odyssey'
]
word = random.choice(wordlist).lower()
difficulty = {
    'easy': 10,
    'medium': 7,
    'hard': 5,
    'hardcore': 1
}
diff = difficulty['medium']

hidden = '_'*len(word)

def hangman() -> None:
    global hidden, diff
    attempts = 0
    guessed = set()

    while True:
        try:
            print('='*5 + ' DIFFICULTY ' + '='*5)
            print('1. Easy')
            print('2. Medium')
            print('3. Hard')
            print('4. Hardcore')
            print('=' * 22)
            choice: str = input("Enter a difficulty level: ").strip().lower()
            if choice in difficulty.keys():
                diff = difficulty[choice]
                break
            elif choice.isdigit() and 1 <= int(choice) <= 4:
                diff = difficulty[list(difficulty.keys())[int(choice)-1]]
                break
            else:
                raise ValueError("Not a valid difficulty option")
        except ValueError as err:
            print(f"[Error] {err}.")

    while True:
        print(hidden)
        try:
            guess = input("Enter the letter (or the word): ").lower()
            if not guess.isalpha():
                raise ValueError("Letter (or word) is not in the alphabet")
            if guess in guessed:
                print("You already guessed that letter.")
                continue
            elif guess not in guessed:
                guessed.add(guess)
            if guess == word:
                print(f"Congratulations! Failed Attempts: {attempts}")
                return
            elif len(guess) > 1 and guess != word:
                print(f"You Lost! Attempts: {attempts}, The word was '{word}'")
                return
            elif guess not in word:
                attempts += 1
                if attempts == diff:
                    print(f"You Lost! Attempts: {attempts}, The word was '{word}'")
                    return
                print(f"Failed attempt! Remaining attempts: {diff - attempts}")
            else:
                for i, letter in enumerate(word):
                    if guess == letter:
                        hidden = letter.upper() + hidden[i+1:] if i == 0 else hidden[:i] + letter + hidden[i+1:]
                        if hidden.lower() == word:
                            print(f"Congratulations! Failed Attempts: {attempts}")
                            return

        except ValueError as err:
            print(f"[Error] {err}.")
        except (KeyboardInterrupt, EOFError):
            print("\nGame interrupted. Exiting gracefully...")
            return

if __name__ == "__main__":
    hangman()