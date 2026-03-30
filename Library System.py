# =============== Library System

class Book:
    def __init__(self,name,author):
        self.name =name
        self.author = author

class Library:
    def __init__(self):
        self.books = []

    def add_book(self,name,author):
        b= Book(name , author)
        self.books.append(b)

    def show_books(self):
        for b in self.books:
            print(b.name,"-",b.author)

class LibrarySystem:
    def __init__(self):
        self.library = Library()

system = LibrarySystem()
system.library.add_book("python","asd")

system.library.show_books()

del system

l=Library()
l.add_book("sdsd","eqwewe")
l.show_books()