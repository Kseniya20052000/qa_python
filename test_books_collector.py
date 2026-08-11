import pytest

@pytest.mark.parametrize("book_name", [
    "Война и мир",
    "Маленький принц",
])
def test_add_new_book_success(collector, book_name):
    """Тест успешного добавления книги"""
    initial_count = len(collector.books_genre)
    collector.add_new_book(book_name)
    final_count = len(collector.books_genre)

    assert book_name in collector.books_genre
    assert final_count == initial_count + 1


@pytest.mark.parametrize("book_name", [
    "",
    "Слишком длинное название книги, которое превышает 40 символов",
])
def test_add_new_book_fail(collector, book_name):
    """Тест отказа в добавлении книги (пустое или слишком длинное название)"""
    initial_count = len(collector.books_genre)
    collector.add_new_book(book_name)
    final_count = len(collector.books_genre)

    assert book_name not in collector.books_genre
    assert final_count == initial_count


def test_add_duplicate_book(collector):
    """Тест на добавление дубликата книги"""
    book_name = "Уникальная книга"
    collector.add_new_book(book_name)
    initial_count = len(collector.books_genre)
    collector.add_new_book(book_name)  # попытка добавить дубликат
    final_count = len(collector.books_genre)

    assert final_count == initial_count  # количество книг не изменилось


def test_set_book_genre(collector):
    """Тест для set_book_genre"""
    book_name = "Фэнтези книга"
    genre = "Фантастика"
    collector.add_new_book(book_name)
    collector.set_book_genre(book_name, genre)
    assert collector.get_book_genre(book_name) == genre


def test_get_book_genre(collector):
    """Тест для get_book_genre"""
    book_name = "Детектив"
    genre = "Детективы"
    collector.add_new_book(book_name)
    collector.set_book_genre(book_name, genre)
    result = collector.get_book_genre(book_name)
    assert result == genre


@pytest.mark.parametrize("test_books, target_genre, expected_books", [
    ([("Книга 1", "Фантастика"), ("Книга 2", "Фантастика")], "Фантастика", ["Книга 1", "Книга 2"]),
    ([("Книга 3", "Ужасы")], "Фантастика", []),
    ([], "Фантастика", []),
])
def test_get_books_with_specific_genre(collector, test_books, target_genre, expected_books):
    """Тест для get_books_with_specific_genre"""
    for book_name, genre in test_books:
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
    result = collector.get_books_with_specific_genre(target_genre)
    assert sorted(result) == sorted(expected_books)


def test_get_books_genre(collector):
    """Тест для get_books_genre"""
    test_books = [("Книга А", "Фантастика"), ("Книга Б", "Комедии")]
    expected_dict = {}
    for book_name, genre in test_books:
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        expected_dict[book_name] = genre
    result = collector.get_books_genre()
    assert result == expected_dict


def test_get_books_for_children(collector):
    """Тест для get_books_for_children"""
    collector.add_new_book("Детская сказка")
    collector.set_book_genre("Детская сказка", "Мультфильмы")

    collector.add_new_book("Страшная история")
    collector.set_book_genre("Страшная история", "Ужасы")

    collector.add_new_book("Весёлый рассказ")
    collector.set_book_genre("Весёлый рассказ", "Комедии")

    result = collector.get_books_for_children()
    assert "Детская сказка" in result
    assert "Весёлый рассказ" in result
    assert "Страшная история" not in result


def test_get_books_count_empty(collector):
    """Тест для пустой коллекции"""
    assert collector.get_books_count() == 0


def test_get_books_count_with_books(collector):
    """Тест с несколькими книгами в коллекции"""
    collector.add_new_book("Книга 1")
    collector.add_new_book("Книга 2")
    collector.add_new_book("Книга 3")
    assert collector.get_books_count() == 3


def test_add_book_in_favorites(collector):
    """Тест для add_book_in_favorites"""
    book_name = "Любимая книга"
    collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    assert book_name in collector.get_list_of_favorites_books()


def test_add_nonexistent_book_to_favorites(collector):
    """Попытка добавить несуществующую книгу в избранное"""
    collector.add_book_in_favorites("Несуществующая книга")
    assert len(collector.get_list_of_favorites_books()) == 0


def test_add_duplicate_to_favorites(collector):
    """Попытка добавить одну и ту же книгу дважды в избранное"""
    book_name = "Уникальная книга"
    collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    collector.add_book_in_favorites(book_name)
    assert len(collector.get_list_of_favorites_books()) == 1
    assert book_name in collector.get_list_of_favorites_books()


def test_delete_book_from_favorites(collector):
    """Удаление книги из избранного"""
    book_name = "Книга для удаления"
    collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    collector.delete_book_from_favorites(book_name)
    assert book_name not in collector.get_list_of_favorites_books()


def test_delete_nonexistent_from_favorites(collector):
    """Попытка удалить несуществующую книгу из избранного"""
    initial_favorites = collector.get_list_of_favorites_books().copy()
    collector.delete_book_from_favorites("Несуществующая книга")
    assert collector.get_list_of_favorites_books() == initial_favorites


def test_get_list_of_favorites_books(collector):
    """Получение списка избранных книг"""
    favorite_books = ["Книга А", "Книга Б", "Книга В"]
    for book in favorite_books:
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
    result = collector.get_list_of_favorites_books()
    assert sorted(result) == sorted(favorite_books)
