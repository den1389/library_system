from typing import List
from src.models.book import Book
from src.models.user import User
from src.repositories.book_repository import BookRepository
from src.repositories.user_repository import UserRepository
from src.dto.library_dto import RegisterUserDTO, AddBookDTO, BorrowBookDTO, ReturnBookDTO


class LibraryService:
    def __init__(self, book_repo: BookRepository, user_repo: UserRepository):
        self._book_repo = book_repo
        self._user_repo = user_repo

    def register_user(self, dto: RegisterUserDTO) -> User:
        if not dto.name or not dto.name.strip():
            raise ValueError("User name cannot be empty.")
        if not dto.email or "@" not in dto.email:
            raise ValueError("Invalid email address.")
        return self._user_repo.add(dto.name.strip(), dto.email.strip())

    def add_book(self, dto: AddBookDTO) -> Book:
        if not dto.title or not dto.title.strip():
            raise ValueError("Book title cannot be empty.")
        if not dto.author or not dto.author.strip():
            raise ValueError("Book author cannot be empty.")
        return self._book_repo.add(dto.title.strip(), dto.author.strip(), dto.isbn.strip())

    def borrow_book(self, dto: BorrowBookDTO) -> Book:
        user = self._user_repo.get_by_id(dto.user_id)
        if user is None:
            raise ValueError(f"User with id {dto.user_id} does not exist.")

        book = self._book_repo.get_by_id(dto.book_id)
        if book is None:
            raise ValueError(f"Book with id {dto.book_id} does not exist.")

        if not book.is_available:
            raise ValueError(f"Book '{book.title}' is already borrowed.")

        book.is_available = False
        book.borrowed_by = user.id
        user.borrowed_books.append(book.id)

        self._book_repo.save(book)
        self._user_repo.save(user)
        return book

    def return_book(self, dto: ReturnBookDTO) -> Book:
        user = self._user_repo.get_by_id(dto.user_id)
        if user is None:
            raise ValueError(f"User with id {dto.user_id} does not exist.")

        book = self._book_repo.get_by_id(dto.book_id)
        if book is None:
            raise ValueError(f"Book with id {dto.book_id} does not exist.")

        if book.is_available:
            raise ValueError(f"Book '{book.title}' is not currently borrowed.")

        if book.borrowed_by != user.id:
            raise ValueError(f"Book '{book.title}' was not borrowed by user {dto.user_id}.")

        book.is_available = True
        book.borrowed_by = None
        user.borrowed_books.remove(book.id)

        self._book_repo.save(book)
        self._user_repo.save(user)
        return book

    def find_book_by_title(self, title: str) -> List[Book]:
        if not title or not title.strip():
            raise ValueError("Search title cannot be empty.")
        return self._book_repo.find_by_title(title.strip())

    def find_book_by_author(self, author: str) -> List[Book]:
        if not author or not author.strip():
            raise ValueError("Search author cannot be empty.")
        return self._book_repo.find_by_author(author.strip())

    def list_available_books(self) -> List[Book]:
        return [b for b in self._book_repo.get_all() if b.is_available]

    def list_all_books(self) -> List[Book]:
        return self._book_repo.get_all()
