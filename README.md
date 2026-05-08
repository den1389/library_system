# Library System — Лабораторна робота 5

## Опис бізнес-сценаріїв

| # | Сценарій | Сервіс | Опис |
|---|----------|--------|------|
| 1 | Реєстрація користувача | `register_user()` | Перевіряє унікальність email та коректність даних, створює запис користувача |
| 2 | Позичання книги | `borrow_book()` | Перевіряє наявність книги та користувача, позначає книгу як недоступну |
| 3 | Повернення книги | `return_book()` | Перевіряє, що книга позичена саме цим користувачем, відновлює доступність |
| 4 | Пошук книги | `find_book_by_title()` / `find_book_by_author()` | Пошук за підрядком у назві або авторі |

## Структура проекту

```
library_system/
├── main.py
├── README.md
├── src/
│   ├── controllers/
│   │   └── library_controller.py
│   ├── services/
│   │   └── library_service.py
│   ├── repositories/
│   │   ├── book_repository.py
│   │   └── user_repository.py
│   ├── models/
│   │   ├── book.py
│   │   └── user.py
│   └── dto/
│       └── library_dto.py
└── tests/
    └── test_library_service.py
```

## Запуск тестів

### Встановлення залежностей

```bash
pip install pytest
```

### Запуск усіх тестів

```bash
cd library_system
python -m pytest tests/ -v
```

### Очікуваний вивід

```
============================= test session starts ==============================
tests/test_library_service.py::test_register_user_success PASSED
tests/test_library_service.py::test_register_user_duplicate_email_raises PASSED
tests/test_library_service.py::test_register_user_invalid_email_raises PASSED
tests/test_library_service.py::test_register_user_empty_name_raises PASSED
tests/test_library_service.py::test_borrow_book_success PASSED
tests/test_library_service.py::test_borrow_book_already_borrowed_raises PASSED
tests/test_library_service.py::test_borrow_book_nonexistent_user_raises PASSED
tests/test_library_service.py::test_borrow_book_nonexistent_book_raises PASSED
tests/test_library_service.py::test_return_book_success PASSED
tests/test_library_service.py::test_return_book_not_borrowed_raises PASSED
tests/test_library_service.py::test_return_book_wrong_user_raises PASSED
tests/test_library_service.py::test_find_book_by_title_success PASSED
tests/test_library_service.py::test_find_book_by_title_no_results PASSED
tests/test_library_service.py::test_find_book_by_author_success PASSED
tests/test_library_service.py::test_find_book_by_title_empty_raises PASSED
tests/test_library_service.py::test_list_available_books_after_borrow PASSED
tests/test_library_service.py::test_add_book_empty_title_raises PASSED
tests/test_library_service.py::test_user_borrowed_books_tracked PASSED
============================== 18 passed in 0.04s ==============================
```

### Запуск демо CLI

```bash
python main.py
```

## Запуск лінтера

```bash
pip install flake8
flake8 src/ tests/ --max-line-length=100
```
