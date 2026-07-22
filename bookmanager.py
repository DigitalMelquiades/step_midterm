from datetime import datetime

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
    """ Manages a collection of Book objects: adding, listing and searching """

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
    """ Handles the initialization of the Book Managment System """
    print(f"{'=' * 8} WELCOME TO THE BOOK MANAGER {'=' * 8}")
    manager = BookManager()
    manager.add_book("One Hundred Years of Solitude", "Gabriel Garcia Marquez", 1967)
    manager.add_book("Ficciones", "Jorge Luis Borges", 1941)
    manager.add_book("The Circular Ruins", "Jorge Luis Borges", 1941)
    manager.add_book("Divine Comedy", "Dante Alighieri", 1321)
    manager.add_book("Ulysses", "James Joyce", 1922)
    manager.add_book("The Master and Margarita", "Mikhail Bulgakov", 1967)
    manager.add_book("Pedro Paramo", "Juan Rulfo", 1955)
    manager.add_book("Crane Aux Fleurs Artistiques", "Galaktion Tabidze", 1919)
    manager.add_book("Memento Mori", "Terenti Graneli", 1924)
    manager.add_book("Thus Spoke Zarathustra", "Friedrich Nietzsche", 1885)
    manager.add_book("Faust", "Johann Wolfgang von Goethe", 1808)
    manager.add_book("Steppenwolf", "Herman Hesse", 1927)
    manager.add_book("Siddhartha", "Herman Hesse", 1922)
    manager.add_book("The Silence of the Lambs", "Thomas Harris", 1988)
    manager.add_book("The Autumn of the Patriarch", "Gabriel Garcia Marquez", 1975)
    manager.add_book("Homo Faber", "Max Frisch", 1957)
    manager.add_book("Notes from Underground", "Fyodor Dostoevsky", 1864)
    manager.add_book("White Nights", "Fyodor Dostoevsky", 1848)
    manager.add_book("Zebulon", "Jemal Karchkhadze", 1988)
    manager.add_book("Antonio and David", "Jemal Karchkhadze", 1987)
    manager.add_book("1984", "George Orwell", 1948)
    manager.add_book("Animal Farm", "George Orwell", 1945)
    manager.add_book("The Stranger", "Albert Camus", 1942)
    manager.add_book("The Myth of Sisyphus", "Albert Camus", 1942)
    manager.add_book("The Metamorphosis", "Franz Kafka", 1915)
    manager.add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    manager.add_book("The Odyssey", "Homer", 751)
    manager.add_book("The Iliad", "Homer", 751)
    manager.add_book("El Aleph", "Jorge Luis Borges", 1945)
    menu(manager)

if __name__ == "__main__":
    main()