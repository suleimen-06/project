from models import Book
from library import Library
from structures import BorrowQueue, BookGraph
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def main():
    # Создание библиотеки
    library = Library()
    
    # Создание тестовых книг
    books = [
        Book(1, "Война и мир", "Лев Толстой", 1869, "Роман", 4.8, 5),
        Book(2, "Преступление и наказание", "Федор Достоевский", 1866, "Роман", 4.7, 3),
        Book(3, "Мастер и Маргарита", "Михаил Булгаков", 1967, "Фантастика", 4.9, 4),
        Book(4, "1984", "Джордж Оруэлл", 1949, "Антиутопия", 4.5, 6),
        Book(5, "Гарри Поттер", "Джоан Роулинг", 1997, "Фэнтези", 4.9, 8),
    ]
    
    # Добавление книг в библиотеку
    for book in books:
        library.add_book(book)
    
    # Добавление связей между книгами
    library.graph.add_relation(books[0], books[1], "same_era")
    library.graph.add_relation(books[2], books[3], "dystopian")
    library.graph.add_relation(books[4], books[2], "popular")
    
    print("=== ЭЛЕКТРОННАЯ БИБЛИОТЕЧНАЯ СИСТЕМА ===")
    print("=" * 50)
    
    # 1. Показать все книги
    print("\n1. ВСЕ КНИГИ В БИБЛИОТЕКЕ:")
    library.display_all()
    
    # 2. Поиск по ID
    print("\n2. ПОИСК КНИГИ ПО ID (ID=3):")
    book = library.search_by_id(3)
    print(book if book else "Книга не найдена")
    
    # 3. Поиск по названию (префикс)
    print("\n3. ПОИСК КНИГ ПО НАЗВАНИЮ ('во'):")
    for book in library.search_by_title("во"):
        print(f"  - {book.title}")
    
    # 4. Фильтрация по жанру
    print("\n4. ФИЛЬТРАЦИЯ ПО ЖАНРУ ('Роман'):")
    for book in library.filter_by_genre("Роман"):
        print(f"  - {book.title}")
    
    # 5. Фильтрация по автору
    print("\n5. ФИЛЬТРАЦИЯ ПО АВТОРУ ('Лев Толстой'):")
    for book in library.filter_by_author("Лев Толстой"):
        print(f"  - {book.title}")
    
    # 6. Сортировка по ID
    print("\n6. СОРТИРОВКА ПО ID (Merge Sort):")
    for book in library.get_sorted_by_id():
        print(f"  ID: {book.book_id} - {book.title}")
    
    # 7. Сортировка по рейтингу
    print("\n7. СОРТИРОВКА ПО РЕЙТИНГУ (Quick Sort):")
    for book in library.get_sorted_by_rating():
        print(f"  Рейтинг: {book.rating:.1f} - {book.title}")
    
    # 8. Сортировка по году
    print("\n8. СОРТИРОВКА ПО ГОДУ (Heap Sort):")
    for book in library.get_sorted_by_year():
        print(f"  Год: {book.year} - {book.title}")
    
    # 9. BST обход (по рейтингу)
    print("\n9. БИНАРНОЕ ДЕРЕВО ПОИСКА (Inorder обход по рейтингу):")
    for book in library.get_books_by_rating_bst():
        print(f"  Рейтинг: {book.rating:.1f} - {book.title}")
    
    # 10. Граф связей
    print("\n10. ГРАФ СВЯЗЕЙ МЕЖДУ КНИГАМИ:")
    for book in books:
        related = library.get_related_books(book.title)
        if related:
            print(f"\n{book.title}:")
            for rel_book, relation in related:
                print(f"  -> {rel_book} ({relation})")
    
    # 11. Очередь на выдачу
    print("\n11. ОЧЕРЕДЬ НА ВЫДАЧУ КНИГ:")
    borrow_queue = BorrowQueue()
    borrow_queue.enqueue(books[0])
    borrow_queue.enqueue(books[2])
    borrow_queue.enqueue(books[4])
    
    print(f"Размер очереди: {borrow_queue.size()}")
    print("Выдача книг из очереди:")
    while not borrow_queue.is_empty():
        book = borrow_queue.dequeue()
        print(f"  Выдана: {book.title}")
    
    # 12. Статистика библиотеки
    print("\n12. СТАТИСТИКА БИБЛИОТЕКИ:")
    stats = library.get_statistics()
    print(f"Всего книг: {stats['total_books']}")
    print(f"Жанры: {', '.join(stats['genres'])}")
    print(f"Авторы: {', '.join(stats['authors'])}")
    print(f"Средний рейтинг: {stats['average_rating']:.2f}")
    
    # 13. Удаление книги
    print("\n13. УДАЛЕНИЕ КНИГИ (ID=2):")
    if library.remove_book(2):
        print("Книга успешно удалена")
        print(f"Осталось книг: {len(library.books)}")
    
    # 14. Фильтрация по рейтингу
    print("\n14. ФИЛЬТРАЦИЯ ПО РЕЙТИНГУ (4.8+):")
    for book in library.filter_by_rating(4.8):
        print(f"  Рейтинг: {book.rating:.1f} - {book.title}")
    
    print("\n" + "=" * 50)
    print("Демонстрация завершена!")

if __name__ == "__main__":
    main()