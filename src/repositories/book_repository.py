from typing import List, Optional
from src.models.book import Book


class BookRepository:
    def __init__(self):
        self._books: dict[int, Book] = {}
        self._next_id: int = 1

    def add(self, title: str, author: str, isbn: str) -> Book:
        book = Book(id=self._next_id, title=title, author=author, isbn=isbn)
        self._books[self._next_id] = book
        self._next_id += 1
        return book

    def get_by_id(self, book_id: int) -> Optional[Book]:
        return self._books.get(book_id)

    def get_all(self) -> List[Book]:
        return list(self._books.values())

    def find_by_title(self, title: str) -> List[Book]:
        return [b for b in self._books.values() if title.lower() in b.title.lower()]

    def find_by_author(self, author: str) -> List[Book]:
        return [b for b in self._books.values() if author.lower() in b.author.lower()]

    def save(self, book: Book) -> Book:
        self._books[book.id] = book
        return book
