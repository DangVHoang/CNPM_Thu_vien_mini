from view.console_view import ConsoleView


class AppController:
    def __init__(self, book_controller, reader_controller, ticket_controller):
        self.book_ctrl = book_controller
        self.reader_ctrl = reader_controller
        self.ticket_ctrl = ticket_controller
        self.view = ConsoleView(book_controller, reader_controller, ticket_controller)

    def run(self):
        while True:
            choice = self.view.show_main_menu()
            if choice == "1":
                self._book_menu()
            elif choice == "2":
                self._reader_menu()
            elif choice == "3":
                self._ticket_menu()
            elif choice == "4":
                self._search_books()
            elif choice == "0":
                self.view.show_message("Cảm ơn bạn đã sử dụng hệ thống!", True)
                break

    # ==================== BOOK FUNCTIONS ====================
    def _book_menu(self):
        while True:
            choice = self.view.show_book_menu()
            if choice == "1":
                self._list_books()
            elif choice == "2":
                self._add_book()
            elif choice == "3":
                self._update_book()
            elif choice == "4":
                self._delete_book()
            elif choice == "5":
                self._search_books()
            elif choice == "0":
                break

    def _list_books(self):
        books = self.book_ctrl.get_all_books()
        self.view.display_books(books)

    def _add_book(self):
        book_id, title, author, isbn, quantity = self.view.input_book_data()
        success, msg = self.book_ctrl.add_book(book_id, title, author, isbn, quantity)
        self.view.show_message(msg, success)

    def _update_book(self):
        book_id = self.view.input_book_id()
        title, author, isbn, quantity = self.view.input_book_update_data()
        success, msg = self.book_ctrl.update_book(book_id, title, author, isbn, quantity)
        self.view.show_message(msg, success)

    def _delete_book(self):
        book_id = self.view.input_book_id()
        success, msg = self.book_ctrl.delete_book(book_id)
        self.view.show_message(msg, success)

    def _search_books(self):
        keyword = self.view.input_keyword()
        results = self.book_ctrl.search_books(keyword)
        self.view.display_books(results, f"KẾT QUẢ TÌM KIẾM: '{keyword}'")

    # ==================== READER FUNCTIONS ====================
    def _reader_menu(self):
        while True:
            choice = self.view.show_reader_menu()
            if choice == "1":
                self._list_readers()
            elif choice == "2":
                self._register_reader()
            elif choice == "3":
                self._update_reader()
            elif choice == "4":
                self._delete_reader()
            elif choice == "5":
                self._view_borrow_history()
            elif choice == "0":
                break

    def _list_readers(self):
        readers = self.reader_ctrl.get_all_readers()
        self.view.display_readers(readers)

    def _register_reader(self):
        reader_id, name, email, phone = self.view.input_reader_data()
        success, msg = self.reader_ctrl.register_reader(reader_id, name, email, phone)
        self.view.show_message(msg, success)

    def _update_reader(self):
        reader_id = self.view.input_reader_id()
        name, email, phone = self.view.input_reader_update_data()
        success, msg = self.reader_ctrl.update_reader(reader_id, name, email, phone)
        self.view.show_message(msg, success)

    def _delete_reader(self):
        reader_id = self.view.input_reader_id()
        success, msg = self.reader_ctrl.delete_reader(reader_id)
        self.view.show_message(msg, success)

    def _view_borrow_history(self):
        reader_id = self.view.input_reader_id()
        reader = self.reader_ctrl.find_by_id(reader_id)
        if not reader:
            self.view.show_message("Không tìm thấy độc giả!", False)
            return
        history = self.reader_ctrl.get_borrow_history(reader_id, self.ticket_ctrl)
        self.view.display_tickets(history, f"LỊCH SỬ MƯỢN SÁCH - {reader.name}")

    # ==================== TICKET FUNCTIONS ====================
    def _ticket_menu(self):
        while True:
            choice = self.view.show_ticket_menu()
            if choice == "1":
                self._list_tickets()
            elif choice == "2":
                self._create_ticket()
            elif choice == "3":
                self._return_books()
            elif choice == "4":
                self._view_tickets_by_reader()
            elif choice == "0":
                break

    def _list_tickets(self):
        tickets = self.ticket_ctrl.get_all_tickets()
        self.view.display_tickets(tickets)

    def _create_ticket(self):
        ticket_id, reader_id, borrow_date, due_date, book_ids = self.view.input_ticket_data()

        # Kiểm tra độc giả có tồn tại không
        reader = self.reader_ctrl.find_by_id(reader_id)
        if not reader:
            self.view.show_message("Độc giả không tồn tại!", False)
            return

        # Kiểm tra sách có tồn tại và còn số lượng không
        for bid in book_ids:
            book = self.book_ctrl.find_by_id(bid)
            if not book:
                self.view.show_message(f"Sách '{bid}' không tồn tại!", False)
                return
            if book.quantity <= 0:
                self.view.show_message(f"Sách '{book.title}' đã hết (số lượng = 0)!", False)
                return

        # Giảm số lượng sách khi mượn
        for bid in book_ids:
            book = self.book_ctrl.find_by_id(bid)
            book.quantity -= 1
            self.book_ctrl.update_book(bid, quantity=book.quantity)

        success, msg = self.ticket_ctrl.create_ticket(ticket_id, reader_id, borrow_date, due_date, book_ids)
        self.view.show_message(msg, success)

    def _return_books(self):
        ticket_id = self.view.input_ticket_id()
        ticket = self.ticket_ctrl.find_by_id(ticket_id)
        if not ticket:
            self.view.show_message("Không tìm thấy phiếu mượn!", False)
            return

        return_date = self.view.input_return_date()
        success, msg = self.ticket_ctrl.return_books(ticket_id, return_date)

        # Tăng lại số lượng sách khi trả
        if success:
            for bid in ticket.books:
                book = self.book_ctrl.find_by_id(bid)
                if book:
                    book.quantity += 1
                    self.book_ctrl.update_book(bid, quantity=book.quantity)

        self.view.show_message(msg, success)

    def _view_tickets_by_reader(self):
        reader_id = self.view.input_reader_id()
        tickets = self.ticket_ctrl.get_tickets_by_reader(reader_id)
        reader = self.reader_ctrl.find_by_id(reader_id)
        reader_name = reader.name if reader else reader_id
        self.view.display_tickets(tickets, f"PHIẾU MƯỢN - {reader_name}")