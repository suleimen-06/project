from models import Book
from structures import BookBST, Trie, BookGraph
from utils import merge_sort_by_id, quick_sort_by_rating, heap_sort_by_year

class Library:
    def __init__(self):
        self.books = []
        self.book_map = {}
        self.genre_index = {}
        self.author_index = {}
        self.bst = BookBST()
        self.trie = Trie()
        self.graph = BookGraph()
    
    def add_book(self, book):
        """Добавить книгу в библиотеку"""
        self.books.append(book)
        self.book_map[book.book_id] = book
        
        # Индексация по жанру
        if book.genre not in self.genre_index:
            self.genre_index[book.genre] = []
        self.genre_index[book.genre].append(book)
        
        # Индексация по автору
        if book.author not in self.author_index:
            self.author_index[book.author] = []
        self.author_index[book.author].append(book)
        
        # Добавление в структуры данных
        self.bst.insert(book)
        self.trie.insert(book.title, book)
        self.trie.insert(book.author, book)
        self.graph.add_book(book)
        
        return True
    
    def remove_book(self, book_id):
        """Удалить книгу по ID"""
        book = self.book_map.get(book_id)
        if not book:
            return False
        
        self.books.remove(book)
        del self.book_map[book_id]
        
        # Удаление из индексов
        if book.genre in self.genre_index:
            self.genre_index[book.genre].remove(book)
        
        if book.author in self.author_index:
            self.author_index[book.author].remove(book)
        
        return True
    
    def search_by_id(self, book_id):
        """Поиск книги по ID"""
        return self.book_map.get(book_id)
    
    def search_by_title(self, title_prefix):
        """Поиск книг по названию (префиксный поиск)"""
        return self.trie.search(title_prefix)
    
    def filter_by_genre(self, genre):
        """Фильтрация по жанру"""
        return self.genre_index.get(genre, [])
    
    def filter_by_author(self, author):
        """Фильтрация по автору"""
        return self.author_index.get(author, [])
    
    def filter_by_rating(self, min_rating):
        """Фильтрация по рейтингу"""
        return [book for book in self.books if book.rating >= min_rating]
    
    def get_sorted_by_id(self):
        """Получить книги, отсортированные по ID"""
        return merge_sort_by_id(self.books.copy())
    
    def get_sorted_by_rating(self):
        """Получить книги, отсортированные по рейтингу"""
        return quick_sort_by_rating(self.books.copy())
    
    def get_sorted_by_year(self):
        """Получить книги, отсортированные по году"""
        return heap_sort_by_year(self.books.copy())
    
    def get_books_by_rating_bst(self):
        """Получить книги, отсортированные по рейтингу через BST"""
        return self.bst.inorder()
    
    def get_related_books(self, book_title):
        """Получить связанные книги"""
        return self.graph.get_related(book_title)
    
    def get_statistics(self):
        """Получить статистику библиотеки"""
        return {
            'total_books': len(self.books),
            'genres': list(self.genre_index.keys()),
            'authors': list(self.author_index.keys()),
            'average_rating': sum(b.rating for b in self.books) / len(self.books) if self.books else 0
        }
    
    def display_all(self):
        """Показать все книги"""
        for book in self.books:
            print(book)