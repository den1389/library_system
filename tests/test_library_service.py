import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest  # noqa: E402
from src.repositories.book_repository import BookRepository  # noqa: E402
from src.repositories.user_repository import UserRepository  # noqa: E402
from src.services.library_service import LibraryService  # noqa: E402
from src.dto.library_dto import (  # noqa: E402
    RegisterUserDTO, AddBookDTO, BorrowBookDTO, ReturnBookDTO
)


@pytest.fixture
def service():
    book_repo = BookRepository()
    user_repo = UserRepository()
    return LibraryService(book_repo, user_repo)


@pytest.fixture
def service_with_data(service):
    service.register_user(RegisterUserDTO(name="Alice", email="alice@example.com"))
    service.add_book(AddBookDTO(title="Clean Code", author="Robert Martin", isbn="978-0132350884"))
    service.add_book(
        AddBookDTO(title="The Pragmatic Programmer", author="David Thomas", isbn="978-0135957059")
    )
    return service


def test_register_user_success(service):
    user = service.register_user(RegisterUserDTO(name="Bob", email="bob@example.com"))
    assert user.id == 1
    assert user.name == "Bob"
    assert user.email == "bob@example.com"
    assert user.borrowed_books == []


def test_register_user_duplicate_email_raises(service):
    service.register_user(RegisterUserDTO(name="Bob", email="bob@example.com"))
    with pytest.raises(ValueError, match="already exists"):
        service.register_user(RegisterUserDTO(name="Bob2", email="bob@example.com"))


def test_register_user_invalid_email_raises(service):
    with pytest.raises(ValueError, match="Invalid email"):
        service.register_user(RegisterUserDTO(name="Bob", email="not-an-email"))


def test_register_user_empty_name_raises(service):
    with pytest.raises(ValueError, match="cannot be empty"):
        service.register_user(RegisterUserDTO(name="", email="bob@example.com"))


def test_borrow_book_success(service_with_data):
    book = service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))
    assert not book.is_available
    assert book.borrowed_by == 1


def test_borrow_book_already_borrowed_raises(service_with_data):
    service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))
    with pytest.raises(ValueError, match="already borrowed"):
        service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))


def test_borrow_book_nonexistent_user_raises(service_with_data):
    with pytest.raises(ValueError, match="does not exist"):
        service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=999))


def test_borrow_book_nonexistent_book_raises(service_with_data):
    with pytest.raises(ValueError, match="does not exist"):
        service_with_data.borrow_book(BorrowBookDTO(book_id=999, user_id=1))


def test_return_book_success(service_with_data):
    service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))
    book = service_with_data.return_book(ReturnBookDTO(book_id=1, user_id=1))
    assert book.is_available
    assert book.borrowed_by is None


def test_return_book_not_borrowed_raises(service_with_data):
    with pytest.raises(ValueError, match="not currently borrowed"):
        service_with_data.return_book(ReturnBookDTO(book_id=1, user_id=1))


def test_return_book_wrong_user_raises(service_with_data):
    service_with_data.register_user(RegisterUserDTO(name="Carol", email="carol@example.com"))
    service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))
    with pytest.raises(ValueError, match="was not borrowed by user"):
        service_with_data.return_book(ReturnBookDTO(book_id=1, user_id=2))


def test_find_book_by_title_success(service_with_data):
    results = service_with_data.find_book_by_title("Clean")
    assert len(results) == 1
    assert results[0].title == "Clean Code"


def test_find_book_by_title_no_results(service_with_data):
    results = service_with_data.find_book_by_title("Nonexistent Title")
    assert results == []


def test_find_book_by_author_success(service_with_data):
    results = service_with_data.find_book_by_author("Martin")
    assert len(results) == 1
    assert results[0].author == "Robert Martin"


def test_find_book_by_title_empty_raises(service_with_data):
    with pytest.raises(ValueError, match="cannot be empty"):
        service_with_data.find_book_by_title("")


def test_list_available_books_after_borrow(service_with_data):
    available_before = service_with_data.list_available_books()
    assert len(available_before) == 2

    service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))
    available_after = service_with_data.list_available_books()
    assert len(available_after) == 1


def test_add_book_empty_title_raises(service):
    with pytest.raises(ValueError, match="cannot be empty"):
        service.add_book(AddBookDTO(title="", author="Author", isbn="123"))


def test_user_borrowed_books_tracked(service_with_data):
    service_with_data.borrow_book(BorrowBookDTO(book_id=1, user_id=1))
    service_with_data.borrow_book(BorrowBookDTO(book_id=2, user_id=1))

    user_repo = service_with_data._user_repo
    user = user_repo.get_by_id(1)
    assert 1 in user.borrowed_books
    assert 2 in user.borrowed_books
    assert len(user.borrowed_books) == 2
