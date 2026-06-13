from data.data_store import DataStore


class BookController:
    def __init__(self, data_store: DataStore):
        self.data_store = data_store

    def get_all_books(self):
        return self.data_store.load_books()

    def add_book(self, book_id, title, author, isbn, quantity):
        books = self.data_store.load_books()
        # Check duplicate ID
        for b in books:
            if b.book_id == book_id:
                return False, "Mã sách đã tồn tại!"
        from model.book import Book
        new_book = Book(book_id, title, author, isbn, quantity)
        books.append(new_book)
        self.data_store.save_books(books)
        return True, "Thêm sách thành công!"

    def update_book(self, book_id, title=None, author=None, isbn=None, quantity=None):
        books = self.data_store.load_books()
        for b in books:
            if b.book_id == book_id:
                if title is not None:
                    b.title = title
                if author is not None:
                    b.author = author
                if isbn is not None:
                    b.isbn = isbn
                if quantity is not None:
                    b.quantity = quantity
                self.data_store.save_books(books)
                return True, "Cập nhật sách thành công!"
        return False, "Không tìm thấy sách!"

    def delete_book(self, book_id):
        books = self.data_store.load_books()
        for i, b in enumerate(books):
            if b.book_id == book_id:
                books.pop(i)
                self.data_store.save_books(books)
                return True, "Xóa sách thành công!"
        return False, "Không tìm thấy sách!"

    def search_books(self, keyword):
        books = self.data_store.load_books()
        keyword = keyword.lower()
        results = []
        for b in books:
            if (keyword in b.title.lower() or
                keyword in b.author.lower() or
                keyword in b.isbn.lower()):
                results.append(b)
        return results

    def find_by_id(self, book_id):
        books = self.data_store.load_books()
        for b in books:
            if b.book_id == book_id:
                return b
        return None