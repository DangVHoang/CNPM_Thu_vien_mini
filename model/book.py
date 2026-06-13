class Book:
    def __init__(self, book_id, title, author, isbn, quantity, category="", year=0):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.quantity = quantity
        self.category = category
        self.year = year

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "quantity": self.quantity,
            "category": self.category,
            "year": self.year
        }

    @staticmethod
    def from_dict(data):
        return Book(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            isbn=data["isbn"],
            quantity=data["quantity"],
            category=data.get("category", ""),
            year=data.get("year", 0)
        )

    def __str__(self):
        return f"[{self.book_id}] {self.title} - {self.author} (ISBN: {self.isbn}, SL: {self.quantity})"
