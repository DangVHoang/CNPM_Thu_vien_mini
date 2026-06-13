import json
import os
from model.book import Book
from model.reader import Reader
from model.borrow_ticket import BorrowTicket

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
BOOKS_FILE = os.path.join(DATA_DIR, "books.json")
READERS_FILE = os.path.join(DATA_DIR, "readers.json")
TICKETS_FILE = os.path.join(DATA_DIR, "tickets.json")


class DataStore:
    def __init__(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        self._init_file(BOOKS_FILE)
        self._init_file(READERS_FILE)
        self._init_file(TICKETS_FILE)

    def _init_file(self, filepath):
        if not os.path.exists(filepath):
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump([], f, ensure_ascii=False, indent=2)

    # --- Books ---
    def load_books(self):
        with open(BOOKS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [Book.from_dict(item) for item in data]

    def save_books(self, books):
        with open(BOOKS_FILE, "w", encoding="utf-8") as f:
            json.dump([b.to_dict() for b in books], f, ensure_ascii=False, indent=2)

    # --- Readers ---
    def load_readers(self):
        with open(READERS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [Reader.from_dict(item) for item in data]

    def save_readers(self, readers):
        with open(READERS_FILE, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in readers], f, ensure_ascii=False, indent=2)

    # --- Tickets ---
    def load_tickets(self):
        with open(TICKETS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [BorrowTicket.from_dict(item) for item in data]

    def save_tickets(self, tickets):
        with open(TICKETS_FILE, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in tickets], f, ensure_ascii=False, indent=2)