class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")


books = []   # List to store Book objects

while True:
    print("\n1. Return Book")
    print("2. Show the Books")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        title = input("Enter the title of the book: ")
        author = input("Enter the author of the book: ")

        book = Book(title, author)
        books.append(book)   # Store the book in the list

        print(f"Book '{title}' by {author} returned successfully.")

    elif choice == '2':
        if not books:
            print("No books have been returned.")
        else:
            print("\nReturned Books:")
            for b in books:
                b.display_info()
                print("-" * 20)

    elif choice == '3':
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")