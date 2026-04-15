from main import BooksCollector
import pytest


class TestBooksCollector:
    def test_create_new_collector_with_empty_books_genre_and_favorites(self,new_collector):
        assert len(new_collector.books_genre) == 0 and len(new_collector.favorites) == 0

    def test_add_new_book_without_genre(self,new_collector):
        name = "Оно"
        new_collector.add_new_book(name)
        assert new_collector.books_genre[name] == ""

    def test_add_new_book_more_than_40_symbols(self,new_collector):
        name = "а" * 41
        new_collector.add_new_book(name)
        assert new_collector.books_genre.get(name) == None


    def test_set_book_genre_add_genre_for_new_book(self,new_collector):
        name = "Оно"
        genre = "Ужасы"
        new_collector.add_new_book(name)
        new_collector.set_book_genre(name,genre)
        assert new_collector.books_genre[name] == genre

    @pytest.mark.parametrize("genre_name, expected_count",[["Ужасы", 2], ["Мультфильмы",1],["Детективы",0]])
    def test_get_books_with_specific_genre_different_genres(self, new_collector,genre_name,expected_count):
        new_collector.add_new_book("Оно")
        new_collector.set_book_genre("Оно","Ужасы")
        new_collector.add_new_book("Мизери")
        new_collector.set_book_genre("Мизери","Ужасы")
        new_collector.add_new_book("Рататуй")
        new_collector.set_book_genre("Рататуй","Мультфильмы")
        result = new_collector.get_books_with_specific_genre(genre_name)
        assert len(result) == expected_count

    def test_get_books_genre(self, new_collector):
        new_collector.add_new_book("Оно")
        new_collector.set_book_genre("Оно","Ужасы")
        assert new_collector.get_books_genre() == {"Оно":"Ужасы"}

    
    def test_get_books_for_children_without_genre_age_rating(self, new_collector):
        new_collector.add_new_book("Один дома")
        new_collector.set_book_genre("Один дома","Комедии")
        new_collector.add_new_book("Моя ужасная няня")
        new_collector.set_book_genre("Моя ужасная няня","Комедии")
        new_collector.add_new_book("Семь")
        new_collector.set_book_genre("Семь","Детективы")
        result = new_collector.get_books_for_children()
        assert result == ["Один дома","Моя ужасная няня"]

    def test_add_book_in_favorites_add_new_book_in_favorite(self, new_collector):
        name = "Оно"
        new_collector.add_new_book(name)
        new_collector.add_book_in_favorites(name)
        assert new_collector.get_list_of_favorites_books() == ["Оно"]
                                                             
    def test_add_book_in_favorites_unadded_book_is_not_in_favorites(self,new_collector):
        name = "Оно"
        new_collector.add_book_in_favorites(name)
        assert new_collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites(self, new_collector):
        new_collector.add_new_book("Оно")
        new_collector.add_book_in_favorites("Оно")
        new_collector.add_new_book("Сияние")
        new_collector.add_book_in_favorites("Сияние")
        new_collector.delete_book_from_favorites("Оно")
        assert new_collector.get_list_of_favorites_books() == ["Сияние"]

    def test_get_book_genre_get_genre_of_existing_book(self,new_collector):
        name = "Мизери"
        genre = "Ужасы"
        new_collector.add_new_book(name)
        new_collector.set_book_genre(name, genre)
        assert new_collector.get_book_genre(name) == genre

    def test_get_list_of_favorites_books_get_added_book(self,new_collector):
        new_collector.add_new_book("Мизери")
        new_collector.set_book_genre("Мизери", "Ужасы")
        new_collector.add_new_book("Рататуй")
        new_collector.set_book_genre("Рататуй", "Мультфильмы")
        new_collector.add_book_in_favorites("Мизери")
        assert new_collector.get_list_of_favorites_books()== ["Мизери"]