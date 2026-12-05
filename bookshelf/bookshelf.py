class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.read = False

    def mark_as_read(self):
        self.read = True

    def __str__(self):
        status = "Read" if self.read else "Unread"
        return f'[{status:<6}] Title: {self.title:<22} | Author: {self.author:<15} ({self.pages} pgs)'

class Bookshelf:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_catalog(self):
        if len(self.books) == 0:
            print(f"The bookshelf '{self.name}' is empty.\n")
            return

        print(f'=== Catalog: {self.name} ===')
        for index, book in enumerate(self.books, 1):
            print(f'{index}. {book}')

    def read_book(self, index):
        if index < 1 or index > len(self.books):
            print("Invalid book number.")
            return

        book = self.books[index - 1]
        book.mark_as_read()
        print(f"You finished reading '{book.title}'.")

    def delete_book(self, index):
        if index < 1 or index > len(self.books):
            print("Invalid book number.")
            return
        deleted_book = self.books.pop(index - 1)
        print(f"Deleted {deleted_book.title} from {self.name}")

class Reader:
    def __init__(self, name):
        self.name = name
        self.shelf = Bookshelf(self.name)

    def add_new_book(self, title, author, pages):
        new_book = Book(title, author, pages)
        self.shelf.add_book(new_book)
        print(f"{self.name} added '{title}'")

    def check_shelf(self):
        self.shelf.show_catalog()

    def read_book(self, index):
        self.shelf.read_book(index)

    def delete_book(self, index):
        self.shelf.delete_book(index)

bookshelf_1 = Bookshelf("Sci-fi Clasics")

bookshelf_1.show_catalog()

book_1 = Book('1984', 'George Orwell', 328)
book_2 = Book('Brave New World', 'Aldous Huxley', 288)
book_3 = Book('We', 'Yevgeny Zamyatin', 240)

bookshelf_1.add_book(book_1)
bookshelf_1.add_book(book_2)
bookshelf_1.add_book(book_3)

bookshelf_1.show_catalog()
bookshelf_1.read_book(1)
bookshelf_1.read_book(99)

bookshelf_1.delete_book(2)
bookshelf_1.show_catalog()