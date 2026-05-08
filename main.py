from src.repositories.book_repository import BookRepository
from src.repositories.user_repository import UserRepository
from src.services.library_service import LibraryService
from src.controllers.library_controller import LibraryController


def main():
    book_repo = BookRepository()
    user_repo = UserRepository()
    service = LibraryService(book_repo, user_repo)
    controller = LibraryController(service)

    print(controller.register_user("Alice", "alice@example.com"))
    print(controller.register_user("Bob", "bob@example.com"))
    print(controller.add_book("Clean Code", "Robert Martin", "978-0132350884"))
    print(controller.add_book("The Pragmatic Programmer", "David Thomas", "978-0135957059"))
    print(controller.borrow_book(1, 1))
    print(controller.borrow_book(1, 2))
    print(controller.search_by_title("Clean"))
    print(controller.return_book(1, 1))
    print(controller.list_available_books())


if __name__ == "__main__":
    main()
