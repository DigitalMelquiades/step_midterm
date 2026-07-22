import os

DICTIONARY_FILE = 'additional_files/dictionary.txt'

def read_dictionary() -> list:
    """ Reads the text file and returns the data as a list of dictionaries """
    dictionary_array: list = []
    try:
        with open(DICTIONARY_FILE, 'r', encoding='utf=8') as file:
            lines = file.readlines()

            for line in lines:
                words = line.strip().split('|')
                if len(words) == 3:
                    dictionary_array.append({
                        'en': words[0].strip(),
                        'ka': words[1].strip(),
                        'es': words[2].strip()
                    })
    except FileNotFoundError as err:
        print(f"[Error] {err} Failed to read dictionary")
    return dictionary_array
def add_translation(word_en: str, word_ka: str, word_es: str) -> None:
    """ Appends new word to the directory """
    with open(DICTIONARY_FILE, 'a', encoding='utf-8') as file:
        file.write(f"{word_en}|{word_ka}|{word_es}\n")

def menu() -> None:
    """ Handles menu ot translator app """
    print("\n" + "="*8 + " TRANSLATOR APP " + "="*8)
    print("1. Georgian -> English")
    print("2. Georgian -> Spanish")
    print("3. English -> Georgian")
    print("4. Spanish -> Georgian")
    print("5. English -> Spanish")
    print("6. Spanish -> English")
    print("7. Quit")
    print('='*(16+len(" TRANSLATOR APP ")))
def main() -> None:
    """ Handles the main execution, input validation and translation logic """
    os.makedirs(os.path.dirname(DICTIONARY_FILE), exist_ok=True)
    if not os.path.exists(DICTIONARY_FILE):
        with open(DICTIONARY_FILE, 'w', encoding='utf-8') as file:
            pass

    menu_mapping = {
        '1': ('ka', 'en', 'Georgian', 'English'),
        '2': ('ka', 'es', 'Georgian', 'Spanish'),
        '3': ('en', 'ka', 'English', 'Georgian'),
        '4': ('es', 'ka', 'Spanish', 'Georgian'),
        '5': ('en', 'es', 'English', 'Spanish'),
        '6': ('es', 'en', 'Spanish', 'English')
    }

    while True:
        menu()
        try:
            choice: str = input("Select a translation pair (1-6, q to quit): ").strip().lower()
            if choice == '7' or choice.lower() in ('q', 'quit', 'exit'):
                print("\nThank you for using the Translator App!")
                break
            if choice not in menu_mapping:
                print("[Error] Invalid selection. Please choose a number between 1 and 7.")
                continue
            from_code, to_code, from_name, to_name = menu_mapping[choice]
            word: str = input(f"\nEnter the {from_name} word or phrase to translate: ").strip().lower()
            if not word:
                print("[Error] Input cannot be empty.")
                continue
            translations = read_dictionary(DICTIONARY_FILE)
            found_translation: str = ''

            for entry in translations:
                if entry[from_code].lower() == word:
                    found_translation = entry[to_code]
                    break
            if found_translation:
                print(f"\n[Translation] {from_name}: '{word}' -> {to_name}: '{found_translation}'")
            else:
                print(f'[Not Found] The word "{word}" is not in the dictionary')
                add_choice = input("Would you like to add it as a new word? (y/n): ").strip().lower()
                if add_choice in ('yes','y','si','ki','კი'):
                    print("Provide the word in all three languages to update the database")
                    try:
                        new_en = input("English: ").strip().lower()
                        new_ka = input("Georgian: ").strip().lower()
                        new_es = input("Spanish: ").strip().lower()

                        if not new_en or not new_ka or not new_es:
                            raise ValueError("All three languages must be presented")

                        add_translation(new_en,new_ka,new_es)
                        print("Successfully updated the database")
                    except ValueError as err:
                        print(f"[Error] {err} Word was not added")
                else:
                    print("Returning to the main menu")
        except (KeyboardInterrupt, EOFError):
            print("\nProgram interrupted safely. Goodbye!")
            break

if __name__ == "__main__":
    main()