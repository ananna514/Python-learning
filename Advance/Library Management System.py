class Book:
    def __init__(self, Book_ID, title, author):
        self.Book_ID = Book_ID
        self.title = title
        self.author = author
        self.available = True

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.Book_ID in self.books:
            print("Book ID already exists")
        else:
            self.books[book.Book_ID] = book
            print("Book added successfully")

    def display_books(self):

        for book in self.books.values():
            print("Book ID:", book.Book_ID)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Available:", book.available)
            
    def borrow_book(self, Book_ID):
        if Book_ID not in self.books:
            print("Book not found")

        elif self.books[Book_ID].available:
            self.books[Book_ID].available = False
            print("Book borrowed successfully")

        else:
            print("Book is already borrowed")

    def return_book(self, Book_ID):
        if Book_ID not in self.books:
            print("Book not found")

        elif not self.books[Book_ID].available:
            self.books[Book_ID].available = True
            print("Book returned successfully")

        else:
            print("This book was not borrowed")

library = Library()

book1 = Book(101, "Namaal", "Nemrah Ahmed")
book2 = Book(102, "Peer e Kameel", "Umera Ahmed")
book3 = Book(103, "Himu", "Humayun Ahmed")
book4 = Book(104, "Devdas", "Sharatchandra")
book5 = Book(105, "Jannat ke Patte", "Nemrah Ahmed")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)

library.display_books()

library.borrow_book(101)
library.borrow_book(101)

library.return_book(101)
library.return_book(102)

library.display_books()
