import pytest
from main import BooksCollector

class TestBooksCollector:

    @pytest.fixture
    def collector(self):
        """Фикстура — экземпляр BooksCollector для тестов"""
        return BooksCollector()

    # Тест для add_new_book
    @pytest.mark.parametrize("book_name, expected_result", [
        ("Короткий", True),  # короткая книга
        ("Книга с названием ровно 40 символов!!!!", True),  # ровно 40 символов
        ("", False),  # пустая строка
        ("Слишком длинное название книги, которое превышает 40 символов", False),  # >40 символов
    ])
    def test_add_new_book(self, collector, book_name, expected_result):
        initial_count = len(collector.books_genre)
        collector.add_new_book(book_name)
        final_count = len(collector.books_genre)

        if expected_result:
            assert book_name in collector.books_genre
            assert final_count == initial_count + 1
        else:
            assert book_name not in collector.books_genre
            assert final_count == initial_count

    # Тест на добавление дубликата книги
    def test_add_duplicate_book(self, collector):
        book_name = "Уникальная книга"
        collector.add_new_book(book_name)
        initial_count = len(collector.books_genre)
        collector.add_new_book(book_name)  # попытка добавить дубликат
        final_count = len(collector.books_genre)
        assert final_count == initial_count  # количество книг не изменилось

    # Тест для set_book_genre
    def test_set_book_genre(self, collector):
        book_name = "Фэнтези книга"
        genre = "Фантастика"
        # сначала добавляем книгу
        collector.add_new_book(book_name)
        # устанавливаем жанр
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == genre

    # Тест для get_book_genre
    def test_get_book_genre(self, collector):
        book_name = "Детектив"
        genre = "Детективы"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        result = collector.get_book_genre(book_name)
        assert result == genre

    # Тест для get_books_with_specific_genre
    @pytest.mark.parametrize("test_books, target_genre, expected_books", [
        ([("Книга 1", "Фантастика"), ("Книга 2", "Фантастика")], "Фантастика", ["Книга 1", "Книга 2"]),
        ([("Книга 3", "Ужасы")], "Фантастика", []),  # жанр не совпадает
        ([], "Фантастика", []),  # нет книг
    ])
    def test_get_books_with_specific_genre(self, collector, test_books, target_genre, expected_books):
        for book_name, genre in test_books:
            collector.add_new_book(book_name)
            collector.set_book_genre(book_name, genre)
        result = collector.get_books_with_specific_genre(target_genre)
        assert sorted(result) == sorted(expected_books)


    # Тест для get_books_genre
    def test_get_books_genre(self, collector):
        test_books = [("Книга А", "Фантастика"), ("Книга Б", "Комедии")]
        expected_dict = {}
        for book_name, genre in test_books:
            collector.add_new_book(book_name)
            collector.set_book_genre(book_name, genre)
            expected_dict[book_name] = genre
        result = collector.get_books_genre()
        assert result == expected_dict

    # Тест для get_books_for_children
    def test_get_books_for_children(self, collector):
        # добавляем книги разных жанров
        collector.add_new_book("Детская сказка")
        collector.set_book_genre("Детская сказка", "Мультфильмы")  # без возрастного рейтинга
        collector.add_new_book("Страшная история")
        collector.set_book_genre("Страшная история", "Ужасы")  # с возрастным рейтингом
        collector.add_new_book("Весёлый рассказ")
        collector.set_book_genre("Весёлый рассказ", "Комедии")  # без возрастного рейтинга
        result = collector.get_books_for_children()
        assert "Детская сказка" in result
        assert "Весёлый рассказ" in result
        assert "Страшная история" not in result  # книги с возрастным рейтингом не должны быть


    def test_get_books_count_empty(self, collector):
    #Тест для пустой коллекции."""
        assert collector.get_books_count() == 0


    def test_get_books_count_with_books(self, collector):
    #Тест с несколькими книгами в коллекции."""
    # Добавляем несколько книг
        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")
        collector.add_new_book("Книга 3")
    # Проверяем, что счётчик показывает правильное количество
        assert collector.get_books_count() == 3

    # Тест для add_book_in_favorites
    def test_add_book_in_favorites(self, collector):
    # Добавление книги в избранное.
        book_name = "Любимая книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)

        assert book_name in collector.get_list_of_favorites_books()

    def test_add_nonexistent_book_to_favorites(self, collector):
    # Попытка добавить несуществующую книгу в избранное.
        collector.add_book_in_favorites("Несуществующая книга")

        assert len(collector.get_list_of_favorites_books()) == 0

    def test_add_duplicate_to_favorites(self, collector):
    # Попытка добавить одну и ту же книгу дважды в избранное.
        book_name = "Уникальная книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.add_book_in_favorites(book_name)  # повторная попытка

    # В избранном должна быть только одна копия
        assert len(collector.get_list_of_favorites_books()) == 1
        assert book_name in collector.get_list_of_favorites_books()

    # Тест для delete_book_from_favorites
    def test_delete_book_from_favorites(self, collector):
    # Удаление книги из избранного.
        book_name = "Книга для удаления"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.delete_book_from_favorites(book_name)

        assert book_name not in collector.get_list_of_favorites_books()

    def test_delete_nonexistent_from_favorites(self, collector):
    # Попытка удалить несуществующую книгу из избранного.
        initial_favorites = collector.get_list_of_favorites_books().copy()
        collector.delete_book_from_favorites("Несуществующая книга")
    # Список избранного не должен измениться
        assert collector.get_list_of_favorites_books() == initial_favorites

    # Тест для get_list_of_favorites_books
    def test_get_list_of_favorites_books(self, collector):
    # Получение списка избранных книг.
        favorite_books = ["Книга А", "Книга Б", "Книга В"]

        for book in favorite_books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)

        result = collector.get_list_of_favorites_books()
        assert sorted(result) == sorted(favorite_books)


