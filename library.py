# Sample collection of 5 books (added "borrowed" counter to each book)
books = [
    {"title": "Python Basics", "author": "Ali", "category": "Coding", "total": 3, "available": 3, "borrowed": 4},
    {"title": "Math 101", "author": "Sara", "category": "Science", "total": 2, "available": 1, "borrowed": 2},
    {"title": "World History", "author": "John", "category": "History", "total": 4, "available": 0, "borrowed": 6},
    {"title": "Clean Code", "author": "Robert", "category": "Coding", "total": 2, "available": 2, "borrowed": 1},
    {"title": "Physics Fun", "author": "Mina", "category": "Science", "total": 5, "available": 5, "borrowed": 3}
]

def get_status(book):
    if book["available"] == book["total"]:
        return "Available"
    elif book["available"] > 0:
        return "Partially Available"
    else:
        return "Out of Stock"

def register_book():
    title = input("Book title: ")
    author = input("Author: ")
    category = input("Category: ")
    copies = int(input("Number of copies: "))
    books.append({"title": title, "author": author, "category": category, "total": copies, "available": copies, "borrowed": 0})
    print("Book added!")

def display_books():
    for b in books:
        print(f"{b['title']} by {b['author']} ({b['category']}) - {b['available']}/{b['total']} [{get_status(b)}]")

def search_book():
    keyword = input("Search by title, author, or category: ").lower()
    for b in books:
        if keyword in b["title"].lower() or keyword in b["author"].lower() or keyword in b["category"].lower():
            print(f"Found: {b['title']} by {b['author']} - {get_status(b)}")

def borrow_book():
    title = input("Enter book title to borrow: ").lower()
    for b in books:
        if b["title"].lower() == title:
            if b["available"] > 0:
                b["available"] -= 1
                b["borrowed"] += 1  # Track how many times it was borrowed
                print("You borrowed the book!")
            else:
                print("Sorry, out of stock.")
            return
    print("Book not found.")

def return_book():
    title = input("Enter book title to return: ").lower()
    for b in books:
        if b["title"].lower() == title:
            if b["available"] < b["total"]:
                b["available"] += 1
                print("Book returned!")
            else:
                print("All copies are already in the library.")
            return
    print("Book not found.")

def library_summary():
    total_titles = len(books)
    total_copies = sum(b["total"] for b in books)
    available_copies = sum(b["available"] for b in books)
    print(f"Titles: {total_titles} | Total Copies: {total_copies} | Available Copies: {available_copies}")

def most_borrowed():
    # Sort books from highest borrowed count to lowest
    ranked = sorted(books, key=lambda b: b["borrowed"], reverse=True)
    print("\n--- Most Borrowed Books ---")
    for i, b in enumerate(ranked, start=1):
        print(f"{i}. {b['title']} - Borrowed {b['borrowed']} times")

# Main Menu Loop
while True:
    print("\n1. Add  2. View All  3. Search  4. Borrow  5. Return  6. Summary  7. Most Borrowed  8. Exit")
    choice = input("Choose an option (1-8): ")

    if choice == "1":
        register_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        library_summary()
    elif choice == "7":
        most_borrowed()
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
