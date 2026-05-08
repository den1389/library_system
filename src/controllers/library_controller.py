from src.services.library_service import LibraryService
from src.dto.library_dto import RegisterUserDTO, AddBookDTO, BorrowBookDTO, ReturnBookDTO


class LibraryController:
    def __init__(self, service: LibraryService):
        self._service = service

    def register_user(self, name: str, email: str) -> dict:
        try:
            user = self._service.register_user(RegisterUserDTO(name=name, email=email))
            return {"success": True, "user_id": user.id,
                    "message": f"User '{user.name}' registered."}
        except ValueError as e:
            return {"success": False, "message": str(e)}

    def add_book(self, title: str, author: str, isbn: str) -> dict:
        try:
            book = self._service.add_book(AddBookDTO(title=title, author=author, isbn=isbn))
            return {"success": True, "book_id": book.id, "message": f"Book '{book.title}' added."}
        except ValueError as e:
            return {"success": False, "message": str(e)}

    def borrow_book(self, book_id: int, user_id: int) -> dict:
        try:
            book = self._service.borrow_book(BorrowBookDTO(book_id=book_id, user_id=user_id))
            return {
                "success": True,
                "message": f"Book '{book.title}' borrowed by user {user_id}."
            }
        except ValueError as e:
            return {"success": False, "message": str(e)}

    def return_book(self, book_id: int, user_id: int) -> dict:
        try:
            book = self._service.return_book(ReturnBookDTO(book_id=book_id, user_id=user_id))
            return {"success": True, "message": f"Book '{book.title}' returned."}
        except ValueError as e:
            return {"success": False, "message": str(e)}

    def search_by_title(self, title: str) -> dict:
        try:
            books = self._service.find_book_by_title(title)
            return {
                "success": True,
                "results": [{"id": b.id, "title": b.title, "author": b.author} for b in books]
            }
        except ValueError as e:
            return {"success": False, "message": str(e)}

    def search_by_author(self, author: str) -> dict:
        try:
            books = self._service.find_book_by_author(author)
            return {
                "success": True,
                "results": [{"id": b.id, "title": b.title, "author": b.author} for b in books]
            }
        except ValueError as e:
            return {"success": False, "message": str(e)}

    def list_available_books(self) -> dict:
        books = self._service.list_available_books()
        return {
            "success": True,
            "results": [{"id": b.id, "title": b.title, "available": b.is_available} for b in books]
        }
