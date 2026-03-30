#=== Library - Books - Pages (Example of Composition) ===

class Page:
    def __init__(self,content):
        self.content = content
        print(f"Page created with content{self.content}")

class Book:
    def __init__(self,title,content):
        self.title=title
        print(f"Book {self.title} is created")
        self.pages =[Page(content)]

    def add_page(self,content):
        self.pages.append(Page(content))

class Library:
    def __init__(self,name):
        self.name =name
        self.book = []

    def add_book(self,book):
        self.book.append(book)

    def display_books(self):
        print(f"Library {self.name} has the following books:")

        for book in book.books:
            print(f"Book :{book.title}")

            for page in self.books:
                print(f"Book : {book.title}")
                for page in book.pages:
                    print(f"Page:{page.content}")

library=Library("city Library")
book1 =Book("python prograning","Introducation to python")
book1.add_page("python basic")

library.add_book(book1)