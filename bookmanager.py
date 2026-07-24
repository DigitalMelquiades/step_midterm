import json
import os
from datetime import datetime

BOOKS_FILE = 'additional_files/books.json'


class LibraryItem:
    """ Base class representing a generic item that can be stored in a library """

    def __init__(self, title: str) -> None:
        self.title = title

    @property
    def title(self) -> str:
        return self._title
    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("[Error] Title must be a non-empty string")
        self._title = value.strip()

    def display_info(self) -> None:
        print(f"Title: {self._title}")

class Book(LibraryItem):
    """ Book is-a Library Item that also has an author and a publication year """

    def __init__(self, title: str, author: str, year: int) -> None:
        super().__init__(title)
        self.author = author
        self.year = year

    @property
    def author(self) -> str:
        return self._author
    @author.setter
    def author(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Author must be a non-empty string")
        self._author = value.strip()

    @property
    def year(self) -> int:
        return self._year
    @year.setter
    def year(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Publication must be an integer value")
        if value <= 0 or value > datetime.now().year:
            raise ValueError(f"Publication year must be between 1 and {datetime.now().year}")
        self._year = value

    def display_info(self) -> None:
        """ Overrides LibraryItem.display_info(), thus using polymorphism """
        print('='*16)
        super().display_info()
        print(f"Author: {self._author}")
        print(f"Year: {self._year}")
        print('=' * 16 + '\n')

class BookManager:
    """ Manages a collection of Book objects: adding, listing, searching, and persisting to a JSON file """

    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, title: str, author: str, year: int) -> Book:
        book = Book(title, author, year)
        self._books.append(book)
        return book

    def display_all_books(self) -> None:
        if not self._books:
            print("No books to display")
            return
        print(f"{'='*5} DISPLAYING {len(self._books)} BOOKS {'='*5}")
        for book in self._books:
            book.display_info()

    def search_by_title(self, query: str) -> list[Book]:
        """ Case-insensitive partial match on the title """
        query = query.strip().lower()
        return [book for book in self._books if query in book.title.lower()]

    def load_from_file(self) -> None:
        """ Reads books from BOOKS_FILE into memory, seeding it with defaults on first run """
        os.makedirs(os.path.dirname(BOOKS_FILE), exist_ok=True)

        if not os.path.exists(BOOKS_FILE):
            defaults = [
                {"title": "One Hundred Years of Solitude", "author": "Gabriel Garcia Marquez", "year": 1967},
                {"title": "Ficciones", "author": "Jorge Luis Borges", "year": 1941},
                {"title": "The Circular Ruins", "author": "Jorge Luis Borges", "year": 1941},
                {"title": "Divine Comedy", "author": "Dante Alighieri", "year": 1321},
                {"title": "Ulysses", "author": "James Joyce", "year": 1922},
                {"title": "The Master and Margarita", "author": "Mikhail Bulgakov", "year": 1967},
                {"title": "Pedro Paramo", "author": "Juan Rulfo", "year": 1955},
                {"title": "Crane Aux Fleurs Artistiques", "author": "Galaktion Tabidze", "year": 1919},
                {"title": "Memento Mori", "author": "Terenti Graneli", "year": 1924},
                {"title": "Thus Spoke Zarathustra", "author": "Friedrich Nietzsche", "year": 1885},
                {"title": "Faust", "author": "Johann Wolfgang von Goethe", "year": 1808},
                {"title": "Steppenwolf", "author": "Herman Hesse", "year": 1927},
                {"title": "Siddhartha", "author": "Herman Hesse", "year": 1922},
                {"title": "The Silence of the Lambs", "author": "Thomas Harris", "year": 1988},
                {"title": "The Autumn of the Patriarch", "author": "Gabriel Garcia Marquez", "year": 1975},
                {"title": "Homo Faber", "author": "Max Frisch", "year": 1957},
                {"title": "Notes from Underground", "author": "Fyodor Dostoevsky", "year": 1864},
                {"title": "White Nights", "author": "Fyodor Dostoevsky", "year": 1848},
                {"title": "Zebulon", "author": "Jemal Karchkhadze", "year": 1988},
                {"title": "Antonio and David", "author": "Jemal Karchkhadze", "year": 1987},
                {"title": "1984", "author": "George Orwell", "year": 1948},
                {"title": "Animal Farm", "author": "George Orwell", "year": 1945},
                {"title": "The Stranger", "author": "Albert Camus", "year": 1942},
                {"title": "The Myth of Sisyphus", "author": "Albert Camus", "year": 1942},
                {"title": "The Metamorphosis", "author": "Franz Kafka", "year": 1915},
                {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925},
                {"title": "The Odyssey", "author": "Homer", "year": 751},
                {"title": "The Iliad", "author": "Homer", "year": 751},
                {"title": "El Aleph", "author": "Jorge Luis Borges", "year": 1945},
            ]
            with open(BOOKS_FILE, 'w', encoding='utf-8') as file:
                json.dump(defaults, file, indent=4, ensure_ascii=False)

        try:
            with open(BOOKS_FILE, 'r', encoding='utf-8') as file:
                data = json.load(file)
        except json.JSONDecodeError as err:
            print(f"[Error] {BOOKS_FILE} is corrupted ({err}). Starting with an empty collection.")
            return

        if not isinstance(data, list):
            print(f"[Error] {BOOKS_FILE} does not contain a list of books. Starting with an empty collection.")
            return

        for entry in data:
            try:
                self.add_book(entry['title'], entry['author'], entry['year'])
            except (ValueError, TypeError, KeyError) as err:
                print(f"[Error] Skipping invalid entry in {BOOKS_FILE}: {err}")

    def save_to_file(self) -> None:
        """ Saves the current list of books back into BOOKS_FILE """
        os.makedirs(os.path.dirname(BOOKS_FILE), exist_ok=True)
        data = [{"title": b.title, "author": b.author, "year": b.year} for b in self._books]
        with open(BOOKS_FILE, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

def menu(manager: BookManager) -> None:
    """ Handles the main menu for the Book Management System """
    while True:
        try:
            print("\n" + "=" * 8 + " BOOK MANAGEMENT MENU " + "=" * 8)
            print("1. Add a new Book")
            print("2. View all Books")
            print("3. Search Book by Title")
            print("4. Exit")
            print('='*(16+len(" BOOK MANAGEMENT MENU ")))

            choice: str = input("Select an option (q to exit): ").strip()

            if choice.lower() in ('q','quit','exit'):
                print('\nThanks for using Book Manager')
                return
            if choice == '1':
                title: str = input("Enter title: ")
                author: str = input("Enter author: ")
                while True:
                    try:
                        year: int = int(input("Enter the publication year: "))
                        if year < 0 or year > datetime.now().year:
                            raise ValueError(f"Publication year must be between 1 and {datetime.now().year}.")
                        break
                    except ValueError as err:
                        print(f"[Error] {err} Year must be a valid whole number")
                    except (KeyboardInterrupt, EOFError):
                        print("\nSession interrupted. Securing account and exiting...")
                        return
                try:
                    manager.add_book(title, author, year)
                    manager.save_to_file()
                    print("Book added successfully!")
                except (ValueError, TypeError) as err:
                    print(f"[Error] {err}")
                except (KeyboardInterrupt, EOFError):
                    print("\nSession interrupted. Securing account and exiting...")
                    return
            elif choice == '2':
                manager.display_all_books()
            elif choice == '3':
                query: str = input("Enter a title to search for: ")
                results = manager.search_by_title(query)
                if not results:
                    print("No books matched your search")
                else:
                    print(f"Found {len(results)} book{'s' if len(results) > 1 else ''}: ")
                    for book in results:
                        book.display_info()
            elif choice == '4':
                print("\nThanks for using Book Manager")
                return
            else:
                print("[Error] Invalid Option. Option has to vary between 1-4.")
        except (KeyboardInterrupt, EOFError):
            print("\nSession interrupted. Exiting gracefully...")
            return

def main() -> None:
    """ Handles the initialization of the Book Management System """
    print(f"{'=' * 8} WELCOME TO THE BOOK MANAGER {'=' * 8}")
    manager = BookManager()
    manager.load_from_file()
    menu(manager)

if __name__ == "__main__":
    main()