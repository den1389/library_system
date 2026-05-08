from dataclasses import dataclass
from typing import Optional


@dataclass
class Book:
    id: int
    title: str
    author: str
    isbn: str
    is_available: bool = True
    borrowed_by: Optional[int] = None
