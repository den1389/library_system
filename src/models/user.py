from dataclasses import dataclass, field
from typing import List


@dataclass
class User:
    id: int
    name: str
    email: str
    borrowed_books: List[int] = field(default_factory=list)
