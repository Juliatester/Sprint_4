import pytest
from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize('book_name, should_be_added', [
        ('Война и мир', True),
        ('1984', True),
        ('', False),
        ('О' * 41, False),
        ('   ', False),
    ])
    def test_add_new_book_different_names(self, book_name, should_be_added):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        if should_be_added:
            assert book_name in collector.get_books_genre()
        else:
            assert book_name not in collector.get_books_genre()

    def test_set_book_genre_valid_data(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Несуществующий жанр')
        assert collector.get_book_genre('Дюна') == ''

    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        books = ['Дюна', 'Основание', 'Гиперион']
        for book in books:
            collector.add_new_book(book)
            collector.set_book_genre(book, 'Фантастика')
        
        result = collector.get_books_with_specific_genre('Фантастика')
        assert set(result) == set(books)

    def test_get_books_for_children(self):
        collector = BooksCollector()
        
        child_books = ['Ну погоди!', 'Том и Джерри']
        for book in child_books:
            collector.add_new_book(book)
            collector.set_book_genre(book, 'Мультфильмы')
        
        adult_books = ['Оно', 'Шерлок Холмс']
        for book in adult_books:
            collector.add_new_book(book)
            collector.set_book_genre(book, 'Ужасы')
        
        result = collector.get_books_for_children()
        assert set(result) == set(child_books)

    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert 'Дюна' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')
        assert 'Дюна' not in collector.get_list_of_favorites_books()

    def test_add_duplicate_to_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert collector.get_list_of_favorites_books().count('Дюна') == 1

    def test_add_nonexistent_book_to_favorites(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Несуществующая книга')
        assert 'Несуществующая книга' not in collector.get_list_of_favorites_books()

    def test_get_genre_of_nonexistent_book(self):
        collector = BooksCollector()
        assert collector.get_book_genre('Несуществующая книга') is None

    def test_get_books_genre_method(self):
        collector = BooksCollector()        
        collector.add_new_book('Книга 1')
        collector.set_book_genre('Книга 1', 'Фантастика')
        collector.add_new_book('Книга 2')
        collector.set_book_genre('Книга 2', 'Детективы')        
        expected_genres = {
            'Книга 1': 'Фантастика',
            'Книга 2': 'Детективы'
        }
        assert collector.get_books_genre() == expected_genres

    def test_get_books_genre_empty_collection(self):
        collector = BooksCollector()
        assert collector.get_books_genre() == {}

    def test_get_books_genre_books_without_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга без жанра 1')
        collector.add_new_book('Книга без жанра 2')        
        expected_genres = {
            'Книга без жанра 1': '',
            'Книга без жанра 2': ''
        }
        assert collector.get_books_genre() == expected_genres

    def test_get_book_genre_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book('Книга 1')
        collector.set_book_genre('Книга 1', 'Фантастика')        
        assert collector.get_book_genre('Книга 1') == 'Фантастика'

    def test_get_book_genre_book_without_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга без жанра')    
        assert collector.get_book_genre('Книга без жанра') == ''