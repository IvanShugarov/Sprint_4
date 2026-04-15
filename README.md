test_create_new_collector_with_empty_books_genre_and_favorites - первый тест я решил проверить метод init, что при создании нового объекта класса он создается с пустыми словарем books_genre и списком favorites. В этом тесте я использовал фикстуру - new_collector, которая будет создавать новый объект класса BooksCollector

test_add_new_book_without_genre - во втором тесте я реализовал проверку, что при добавлении новой книги, она создается без жанра

test_add_new_book_more_than_40_symbols - решил покрыть негативный сценарий и проверить, что если попробовать добавить книгу с названием длиннее, чем 40 символов, то она не добавится

test_set_book_genre_add_genre_for_new_book - протестировал метод добавления жанра книге, если такой жанр .существует в списке self.genre, и если книга уже есть в словаре self.books_genre. Так же он проверяет метод get_book_genre, где мы получаем по названию книги ее жанр

test_get_books_with_specific_genre_different_genres - протестировал, что метод правильно фильтрует книги по жанрам и не падает, если книги с указанным жанром нет в словаре books_genre

test_get_books_genre - проверил, что метод возвращает словарь books_genre

test_get_books_for_children_without_genre_age_rating - проверил, что метод не добавляет книги по жанрам, которые указаны в списке self.genre_age_rating

test_add_book_in_favorites_add_new_book_in_favorite - проверил, что метод добавляет книгу в список favorites

test_delete_book_from_favorites - проверил, что метод удаляет переданную книгу и списка favorites

test_add_book_in_favorites_unadded_book_is_not_in_favorites - проверил, что книги, которых нет с словаре book_genre не добавляются в список favorites

метод get_list_of_favorites_books проверяется в трёх последних тестах при вызове списка # qa_python test_create_new_collector_with_empty_books_genre_and_favorites - первый тест я решил проверить метод init, что при создании нового объекта класса он создается с пустыми словарем books_genre и списком favorites. В этом тесте я использовал фикстуру - new_collector, которая будет создавать новый объект класса BookCollector

test_add_new_book_without_genre - во втором тесте я реализовал проверку, что при добавлении новой книги, она создается без жанра

test_add_new_book_more_than_40_symbols - решил покрыть негативный сценарий и проверить, что если попробовать добавить книгу с названием длиннее, чем 40 символов, то она не добавится

test_set_book_genre_add_genre_for_new_book - протестировал метод добавления жанра книге, если такой жанр .существует в списке self.genre, и если книга уже есть в словаре self.books_genre. Так же он проверяет метод get_book_genre, где мы получаем по названию книги ее жанр

test_get_books_with_specific_genre_different_genres - протестировал, что метод правильно фильтрует книги по жанрам и не падает, если книги с указанным жанром нет в словаре books_genre

test_get_books_genre - поправил тест, проверил, что он возвращает правильно заполненный словарь

test_get_books_for_children_without_genre_age_rating - проверил, что метод не добавляет книги по жанрам, которые указаны в списке self.genre_age_rating

test_add_book_in_favorites_add_new_book_in_favorite - проверил, что метод добавляет книгу в список favorites

test_delete_book_from_favorites - проверил, что метод удаляет переданную книгу и списка favorites

test_add_book_in_favorites_unadded_book_is_not_in_favorites - проверил, что книги, которых нет с словаре books_genre не добавляются в список favorites

 test_get_book_genre_get_genre_of_existing_book - проверил, что получаем жанр существующий книги в словаре books_genre по её имени 

test_get_list_of_favorites_books_get_added_book - проверил, что получаем заполненный список избранных книг