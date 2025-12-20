from book import Book
from member import Member
from library import Library


def show_menu():
    print("\n📚 LIBRARY MANAGEMENT SYSTEM")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Books")
    print("6. View All Books")
    print("7. Exit")


def main():
    library = Library()

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            year = input("Year: ")
            library.add_book(Book(title, author, isbn, year))
            print("✅ Book added")

        elif choice == "2":
            name = input("Member name: ")
            member_id = input("Member ID: ")
            library.register_member(Member(name, member_id))
            print("✅ Member registered")

        elif choice == "3":
            member_id = input("Member ID: ")
            isbn = input("Book ISBN: ")
            print(library.borrow_book(member_id, isbn))

        elif choice == "4":
            member_id = input("Member ID: ")
            isbn = input("Book ISBN: ")
            print(library.return_book(member_id, isbn))

        elif choice == "5":
            keyword = input("Search title / author / ISBN: ")
            results = library.search_books(keyword)
            for book in results:
                print(book) if results else print("❌ No books found")

        elif choice == "6":
            for book in library.books.values():
                print(book)

        elif choice == "7":
            print("👋 Exiting system")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
