

library = [] 
borrowed_books = [] 


def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    qty = int(input("Enter number of copies: "))

    book = {
        "title": title,
        "author": author,
        "quantity": qty
    }
    library.append(book)
    print(f"\nBook '{title}' added to the TUP Library!\n")


def view_books():
    if not library:
        print("\nNo books available in the library.\n")
        return

    print("\n--- TUP Library Books ---")
    for i, book in enumerate(library, 1):
        print(f"{i}. {book['title']} by {book['author']} - {book['quantity']} copies")
    print()


def search_book():
    keyword = input("Enter book title or author to search: ").lower()
    found = False

    for book in library:
        if keyword in book['title'].lower() or keyword in book['author'].lower():
            print(f"Found: {book['title']} by {book['author']} - {book['quantity']} copies")
            found = True

    if not found:
        print("No matching book found.\n")


def borrow_book():
    view_books()
    if not library:
        return

    index = int(input("Enter book number to borrow: ")) - 1
    if 0 <= index < len(library):
        if library[index]['quantity'] > 0:
            library[index]['quantity'] -= 1
            borrowed_books.append(library[index]['title'])
            print(f"You borrowed '{library[index]['title']}'.\n")
        else:
            print("Sorry, no copies available.\n")
    else:
        print("Invalid selection.\n")


def return_book():
    if not borrowed_books:
        print("\nNo borrowed books to return.\n")
        return

    print("\n--- Borrowed Books ---")
    for i, title in enumerate(borrowed_books, 1):
        print(f"{i}. {title}")

    index = int(input("Enter number of book to return: ")) - 1
    if 0 <= index < len(borrowed_books):
        title_to_return = borrowed_books.pop(index)
        for book in library:
            if book['title'] == title_to_return:
                book['quantity'] += 1
                break
        print(f"You returned '{title_to_return}'.\n")
    else:
        print("Invalid selection.\n")


def delete_book():
    view_books()
    if not library:
        return

    index = int(input("Enter book number to delete: ")) - 1
    if 0 <= index < len(library):
        removed = library.pop(index)
        print(f"Book '{removed['title']}' deleted from TUP Library.\n")
    else:
        print("Invalid selection.\n")


def menu():
    while True:
        print("=== TUP Library System ===")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            borrow_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            delete_book()
        elif choice == '7':
            print("Exiting TUP Library System. Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

menu()
