class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False
    
    def display(self):
        status = "issued" if self.is_issued else "not issued"
        print(f"{self.book_id}\t{self.title}\t{self.author}\t{status}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book_id = int(input("Enter book ID: "))
        title = input("Enter book title: ")
        author = input("Enter author name: ")

        book = Book(book_id, title, author)
        self.books.append(book)
        print("✅ Book added successfully")

    def display_books(self):
        if not self.books:
            print("No books available")
            return
        
        print("\nID \t Title \t Author \t Status")
        print("----------------------------------------")
        for book in self.books:
            book.display()

    def issue_book(self):
        book_id = int(input("Enter book id to issue book: "))
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_issued:
                    book.is_issued = True
                    print("✅ Book Issued Successfully")
                else:
                    print("❌ Book Already Issued!")
                return
        print("❌ Book Not Found")

    def return_book(self):
        book_id = int(input("Enter Book ID To Return Book: "))
        for book in self.books:
            if book.book_id == book_id:
                if book.is_issued:
                    book.is_issued = False
                    print("✅ Book Returned Successfully.")
                else:
                    print("❌ Book Was Not Issued")
                return
        print("❌ Book Was Not Found")

    def search_book(self):
        keyword = input("Enter ID Or Title To Search Book: ")
        found = False

        for book in self.books:
            if str(book.book_id) == keyword or book.title.lower() == keyword.lower():
                print("\nID \t Title \t Author \t Status")
                print("----------------------------------------")
                book.display()
                found = True

        if not found:
            print("❌ Book Not Found!")

library = Library()
while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    try:
        choice = int(input("Enter your Choice: "))
    except ValueError:
        print("❌ Please enter a valid number")
        continue

    if choice == 1:
        library.add_book()
    elif choice == 2:
        library.display_books()
    elif choice == 3:
        library.issue_book()
    elif choice == 4:
        library.return_book()
    elif choice == 5:
        library.search_book()
    elif choice == 6:
        print("🐼 Thank You! Library System")
        break
    else:
        print("❌ Invalid Choice.")
