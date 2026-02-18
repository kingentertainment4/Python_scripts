"""
Name:isaackabunga
Date:03/03/2025
version:1.0
problem:This program is a library management system with function like borrwing,
returning and displaying a menu choice for user interaction
"""
#
# Predefined list of available books and empty borrow list
available_books = ["Die Another Day", "After the storm", "Catch me if you can", "Titanic"]
borrowed_books = []


def display_books():
    """Display available and borrowed books."""
    print("\nAvailable Books:")
    for book in available_books:
        print(f"- {book}")

    print("\nBorrowed Books:")
    if borrowed_books:
        for book in borrowed_books:
            print(f"- {book}")
    else:
        print("No books borrowed.")


def borrow_book():
    """Allow user to borrow a book from the available list."""
    if not available_books:
        print("No available books to borrow.")
        return

    book_to_borrow = input("Enter the name of the book you want to borrow: ")

    if book_to_borrow in available_books:
        available_books.remove(book_to_borrow)
        borrowed_books.append(book_to_borrow)
        print(f"You have borrowed '{book_to_borrow}'.")
    else:
        print("This book is not available.")


def return_book():
    """Allow user to return a book."""
    if not borrowed_books:
        print("No books to return.")
        return

    book_to_return = input("Enter the name of the book you want to return: ")

    if book_to_return in borrowed_books:
        borrowed_books.remove(book_to_return)
        available_books.append(book_to_return)
        print(f"You have returned '{book_to_return}'.")
    else:
        print("This book was not borrowed.")


def main():
    """Main function to run the library program."""
    while True:
        print("\nLibrary Menu:")
        print("1. Display available and borrowed books")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Exit")
       #user_choice input 1-4
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            display_books()
        elif choice == '2':
            borrow_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


# Runs the program
if __name__ == "__main__":
    main()
