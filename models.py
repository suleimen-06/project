class Book:
    def __init__(self, book_id, title, author, year, genre, rating=0.0, copies=1):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.rating = rating
        self.copies = copies
    
    def __str__(self):
        return (f"ID: {self.book_id}, Title: {self.title}, "
                f"Author: {self.author}, Year: {self.year}, "
                f"Genre: {self.genre}, Rating: {self.rating:.1f}, "
                f"Copies: {self.copies}")
    
    def to_dict(self):
        return {
            'id': self.book_id,
            'title': self.title,
            'author': self.author,
            'year': self.year,
            'genre': self.genre,
            'rating': self.rating,
            'copies': self.copies
        }