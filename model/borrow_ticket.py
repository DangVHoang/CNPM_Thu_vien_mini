from datetime import datetime, timedelta

class BorrowTicket:
    def __init__(self, ticket_id, reader_id, borrow_date, due_date, return_date=None, status="borrowed"):
        self.ticket_id = ticket_id
        self.reader_id = reader_id
        self.borrow_date = borrow_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status  # "borrowed" or "returned"
        self.books = []  # list of book_ids

    def add_book(self, book_id):
        self.books.append(book_id)

    def calculate_fine(self, fine_per_day=5000):
        if self.status == "returned" and self.return_date:
            return_date = datetime.strptime(self.return_date, "%Y-%m-%d")
        else:
            return_date = datetime.now()

        due = datetime.strptime(self.due_date, "%Y-%m-%d")
        overdue_days = (return_date - due).days
        if overdue_days > 0:
            return overdue_days * fine_per_day
        return 0

    def to_dict(self):
        return {
            "ticket_id": self.ticket_id,
            "reader_id": self.reader_id,
            "borrow_date": self.borrow_date,
            "due_date": self.due_date,
            "return_date": self.return_date,
            "status": self.status,
            "books": self.books
        }

    @staticmethod
    def from_dict(data):
        ticket = BorrowTicket(
            ticket_id=data["ticket_id"],
            reader_id=data["reader_id"],
            borrow_date=data["borrow_date"],
            due_date=data["due_date"],
            return_date=data.get("return_date"),
            status=data.get("status", "borrowed"),
        )
        ticket.books = data.get("books", [])
        return ticket

    def __str__(self):
        status_str = "Đã trả" if self.status == "returned" else "Đang mượn"
        return f"[{self.ticket_id}] Độc giả: {self.reader_id} | Mượn: {self.borrow_date} | Hạn: {self.due_date} | {status_str}"