#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Flask Web Application - Hệ thống Quản lý Thư viện Mini
"""
import sys
import io
from datetime import datetime, timedelta

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from flask import Flask, render_template, request, redirect, url_for
from data.data_store import DataStore
from controller.book_controller import BookController
from controller.reader_controller import ReaderController
from controller.ticket_controller import TicketController

app = Flask(__name__)
app.secret_key = "mini-library-secret-key-2024"

# Initialize controllers
data_store = DataStore()
book_controller = BookController(data_store)
reader_controller = ReaderController(data_store)
ticket_controller = TicketController(data_store)


def get_categories():
    """Lấy danh sách thể loại"""
    books = book_controller.get_all_books()
    cats = set()
    for b in books:
        if b.category:
            cats.add(b.category)
    return sorted(cats)


def get_stats():
    """Thống kê tổng quan"""
    books = book_controller.get_all_books()
    readers = reader_controller.get_all_readers()
    tickets = ticket_controller.get_all_tickets()

    total_books = len(books)
    total_copies = sum(b.quantity for b in books)
    total_readers = len(readers)
    total_tickets = len(tickets)
    active_borrows = sum(1 for t in tickets if t.status == "borrowed")

    # Category stats
    cat_count = {}
    for b in books:
        cat = b.category or "Khác"
        cat_count[cat] = cat_count.get(cat, 0) + 1
    categories = sorted(cat_count.items())

    return {
        "total_books": total_books,
        "total_copies": total_copies,
        "total_readers": total_readers,
        "total_tickets": total_tickets,
        "active_borrows": active_borrows,
        "categories": categories,
        "categories_count": len(categories),
    }


# ==================== DASHBOARD ====================
@app.route("/")
def dashboard():
    stats = get_stats()
    books = book_controller.get_all_books()
    # Sort by year descending, take top 5
    recent_books = sorted(books, key=lambda b: b.year, reverse=True)[:5]
    return render_template(
        "dashboard.html",
        title="Bảng điều khiển",
        active_page="dashboard",
        stats=stats,
        recent_books=recent_books,
    )


# ==================== BOOKS ====================
@app.route("/books")
def list_books():
    books = book_controller.get_all_books()
    message = request.args.get("message", "")
    return render_template(
        "books.html",
        title="Quản lý Sách",
        active_page="books",
        books=books,
        message=message,
    )


@app.route("/books/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        book_id = request.form["book_id"].strip()
        title = request.form["title"].strip()
        author = request.form["author"].strip()
        isbn = request.form["isbn"].strip()
        category = request.form.get("category", "").strip()
        year_str = request.form.get("year", "").strip()
        year = int(year_str) if year_str else 0
        quantity = int(request.form["quantity"])

        # Kiểm tra trùng ID
        existing = book_controller.find_by_id(book_id)
        if existing:
            return render_template(
                "book_form.html",
                title="Thêm sách",
                active_page="books",
                categories=get_categories(),
                message="⚠️ Mã sách đã tồn tại!",
                book=None,
            )

        from model.book import Book
        new_book = Book(book_id, title, author, isbn, quantity, category, year)
        books = book_controller.get_all_books()
        books.append(new_book)
        data_store.save_books(books)
        return redirect(url_for("list_books", message="✅ Thêm sách thành công!"))

    return render_template(
        "book_form.html",
        title="Thêm sách mới",
        active_page="books",
        categories=get_categories(),
        book=None,
    )


@app.route("/books/edit/<book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = book_controller.find_by_id(book_id)
    if not book:
        return redirect(url_for("list_books", message="❌ Không tìm thấy sách!"))

    if request.method == "POST":
        title = request.form["title"].strip()
        author = request.form["author"].strip()
        isbn = request.form["isbn"].strip()
        category = request.form.get("category", "").strip()
        year_str = request.form.get("year", "").strip()
        year = int(year_str) if year_str else 0
        quantity = int(request.form["quantity"])

        success, msg = book_controller.update_book(
            book_id, title=title, author=author, isbn=isbn,
            quantity=quantity
        )
        # Cập nhật category và year
        books = book_controller.get_all_books()
        for b in books:
            if b.book_id == book_id:
                b.category = category
                b.year = year
                break
        data_store.save_books(books)

        return redirect(url_for("list_books", message="✅ Cập nhật sách thành công!"))

    return render_template(
        "book_form.html",
        title="Sửa sách",
        active_page="books",
        categories=get_categories(),
        book=book,
    )


@app.route("/books/delete/<book_id>")
def delete_book(book_id):
    success, msg = book_controller.delete_book(book_id)
    return redirect(url_for("list_books", message=f"{'✅' if success else '❌'} {msg}"))


@app.route("/books/search", methods=["GET"])
def search_books():
    keyword = request.args.get("q", "").strip()
    results = []
    if keyword:
        results = book_controller.search_books(keyword)
    return render_template(
        "books.html",
        title=f"Tìm kiếm: {keyword}",
        active_page="books",
        books=results,
        message=f"🔍 Tìm thấy {len(results)} kết quả cho '{keyword}'" if keyword else "",
    )


# ==================== READERS ====================
@app.route("/readers")
def list_readers():
    readers = reader_controller.get_all_readers()
    message = request.args.get("message", "")
    return render_template(
        "readers.html",
        title="Quản lý Độc giả",
        active_page="readers",
        readers=readers,
        message=message,
    )


@app.route("/readers/add", methods=["GET", "POST"])
def add_reader():
    if request.method == "POST":
        reader_id = request.form["reader_id"].strip()
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        success, msg = reader_controller.register_reader(reader_id, name, email, phone)
        if success:
            return redirect(url_for("list_readers", message=f"✅ {msg}"))
        return render_template(
            "reader_form.html",
            title="Đăng ký độc giả",
            active_page="readers",
            message=msg,
            reader=None,
        )

    return render_template(
        "reader_form.html",
        title="Đăng ký độc giả",
        active_page="readers",
        reader=None,
    )


@app.route("/readers/edit/<reader_id>", methods=["GET", "POST"])
def edit_reader(reader_id):
    reader = reader_controller.find_by_id(reader_id)
    if not reader:
        return redirect(url_for("list_readers", message="❌ Không tìm thấy độc giả!"))

    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        success, msg = reader_controller.update_reader(reader_id, name=name, email=email, phone=phone)
        return redirect(url_for("list_readers", message=f"{'✅' if success else '❌'} {msg}"))

    return render_template(
        "reader_form.html",
        title="Sửa độc giả",
        active_page="readers",
        reader=reader,
    )


@app.route("/readers/delete/<reader_id>")
def delete_reader(reader_id):
    success, msg = reader_controller.delete_reader(reader_id)
    return redirect(url_for("list_readers", message=f"{'✅' if success else '❌'} {msg}"))


@app.route("/readers/history/<reader_id>")
def reader_history(reader_id):
    reader = reader_controller.find_by_id(reader_id)
    if not reader:
        return redirect(url_for("list_readers", message="❌ Không tìm thấy độc giả!"))
    tickets = ticket_controller.get_tickets_by_reader(reader_id)
    return render_template(
        "tickets.html",
        title=f"Lịch sử - {reader.name}",
        active_page="readers",
        tickets=tickets,
        message=f"📋 Lịch sử mượn sách của {reader.name}",
    )


# ==================== TICKETS ====================
@app.route("/tickets")
def list_tickets():
    tickets = ticket_controller.get_all_tickets()
    message = request.args.get("message", "")
    return render_template(
        "tickets.html",
        title="Quản lý Mượn/Trả",
        active_page="tickets",
        tickets=tickets,
        message=message,
    )


@app.route("/tickets/add", methods=["GET", "POST"])
def add_ticket():
    if request.method == "POST":
        ticket_id = request.form["ticket_id"].strip()
        reader_id = request.form["reader_id"].strip()
        borrow_date = request.form["borrow_date"].strip()
        due_date = request.form["due_date"].strip()
        book_ids_raw = request.form["book_ids"].strip()
        book_ids = [b.strip() for b in book_ids_raw.split(",") if b.strip()]

        # Kiểm tra độc giả
        reader = reader_controller.find_by_id(reader_id)
        if not reader:
            return render_template(
                "ticket_form.html",
                title="Tạo phiếu mượn",
                active_page="tickets",
                readers=reader_controller.get_all_readers(),
                available_books=book_controller.get_all_books(),
                today=datetime.now().strftime("%Y-%m-%d"),
                message="❌ Độc giả không tồn tại!",
            )

        # Kiểm tra sách còn số lượng không
        for bid in book_ids:
            book = book_controller.find_by_id(bid)
            if not book:
                return render_template(
                    "ticket_form.html",
                    title="Tạo phiếu mượn",
                    active_page="tickets",
                    readers=reader_controller.get_all_readers(),
                    available_books=book_controller.get_all_books(),
                    today=datetime.now().strftime("%Y-%m-%d"),
                    message=f"❌ Sách '{bid}' không tồn tại!",
                )
            if book.quantity <= 0:
                return render_template(
                    "ticket_form.html",
                    title="Tạo phiếu mượn",
                    active_page="tickets",
                    readers=reader_controller.get_all_readers(),
                    available_books=book_controller.get_all_books(),
                    today=datetime.now().strftime("%Y-%m-%d"),
                    message=f"❌ Sách '{book.title}' đã hết (số lượng = 0)!",
                )

        # Tạo phiếu mượn
        success, msg = ticket_controller.create_ticket(
            ticket_id, reader_id, borrow_date, due_date, book_ids
        )
        if not success:
            return render_template(
                "ticket_form.html",
                title="Tạo phiếu mượn",
                active_page="tickets",
                readers=reader_controller.get_all_readers(),
                available_books=book_controller.get_all_books(),
                today=datetime.now().strftime("%Y-%m-%d"),
                message=f"❌ {msg}",
            )

        # Giảm số lượng sách
        for bid in book_ids:
            book = book_controller.find_by_id(bid)
            book.quantity -= 1
            book_controller.update_book(bid, quantity=book.quantity)

        return redirect(url_for("list_tickets", message=f"✅ {msg}"))

    return render_template(
        "ticket_form.html",
        title="Tạo phiếu mượn",
        active_page="tickets",
        readers=reader_controller.get_all_readers(),
        available_books=[b for b in book_controller.get_all_books() if b.quantity > 0],
        today=datetime.now().strftime("%Y-%m-%d"),
    )


@app.route("/tickets/return/<ticket_id>")
def return_ticket(ticket_id):
    ticket = ticket_controller.find_by_id(ticket_id)
    if not ticket:
        return redirect(url_for("list_tickets", message="❌ Không tìm thấy phiếu mượn!"))

    return_date = datetime.now().strftime("%Y-%m-%d")
    success, msg = ticket_controller.return_books(ticket_id, return_date)

    # Tăng lại số lượng sách
    if success:
        for bid in ticket.books:
            book = book_controller.find_by_id(bid)
            if book:
                book.quantity += 1
                book_controller.update_book(bid, quantity=book.quantity)

    return redirect(url_for("list_tickets", message=f"{'✅' if success else '❌'} {msg}"))


@app.route("/tickets/by-reader")
def tickets_by_reader():
    reader_id = request.args.get("reader_id", "").strip()
    if not reader_id:
        return redirect(url_for("list_tickets"))
    tickets = ticket_controller.get_tickets_by_reader(reader_id)
    reader = reader_controller.find_by_id(reader_id)
    reader_name = reader.name if reader else reader_id
    return render_template(
        "tickets.html",
        title=f"Phiếu mượn - {reader_name}",
        active_page="tickets",
        tickets=tickets,
        message=f"📋 Phiếu mượn của '{reader_name}' ({len(tickets)} phiếu)",
    )


if __name__ == "__main__":
    print("=" * 50)
    print("  📚 Hệ thống Quản lý Thư viện Mini")
    print("  ⚡ Web Interface: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, host="127.0.0.1", port=5000)