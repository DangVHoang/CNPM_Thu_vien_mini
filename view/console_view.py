import os


class ConsoleView:
    def __init__(self, book_controller, reader_controller, ticket_controller):
        self.book_controller = book_controller
        self.reader_controller = reader_controller
        self.ticket_controller = ticket_controller

    def clear_screen(self):
        os.system("cls" if os.name == "nt" else "clear")

    def show_header(self, title):
        self.clear_screen()
        print("=" * 60)
        print(f"  {title}")
        print("=" * 60)

    def press_enter_to_continue(self):
        input("\nNhấn Enter để tiếp tục...")

    # ==================== MAIN MENU ====================
    def show_main_menu(self):
        self.show_header("HỆ THỐNG QUẢN LÝ THƯ VIỆN MINI")
        print()
        print("  1. Quản lý Sách")
        print("  2. Quản lý Độc giả")
        print("  3. Quản lý Mượn/Trả sách")
        print("  4. Tìm kiếm sách")
        print("  0. Thoát")
        print("=" * 60)
        try:
            choice = input("  Nhập lựa chọn: ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            return "0"

    # ==================== BOOK MENUS ====================
    def show_book_menu(self):
        self.show_header("QUẢN LÝ SÁCH")
        print()
        print("  1. Xem danh sách sách")
        print("  2. Thêm sách mới")
        print("  3. Sửa thông tin sách")
        print("  4. Xóa sách")
        print("  5. Tìm kiếm sách")
        print("  0. Quay lại")
        print("=" * 60)
        return input("  Nhập lựa chọn: ").strip()

    def display_books(self, books, title="DANH SÁCH SÁCH"):
        self.show_header(title)
        if not books:
            print("\n  📚 Không có sách nào!")
        else:
            print(f"\n  {'Mã':<6} {'Tên sách':<30} {'Tác giả':<20} {'ISBN':<15} {'SL':<4}")
            print("  " + "-" * 75)
            for b in books:
                print(f"  {b.book_id:<6} {b.title:<30} {b.author:<20} {b.isbn:<15} {b.quantity:<4}")
            print("  " + "-" * 75)
            print(f"  Tổng số: {len(books)} sách")
        self.press_enter_to_continue()

    def input_book_data(self):
        print("\n--- NHẬP THÔNG TIN SÁCH ---")
        book_id = input("  Mã sách: ").strip()
        title = input("  Tên sách: ").strip()
        author = input("  Tác giả: ").strip()
        isbn = input("  ISBN: ").strip()
        while True:
            try:
                quantity = int(input("  Số lượng: ").strip())
                break
            except ValueError:
                print("  ❌ Số lượng phải là số nguyên!")
        return book_id, title, author, isbn, quantity

    def input_book_id(self, prompt="  Nhập mã sách: "):
        return input(prompt).strip()

    def input_book_update_data(self):
        print("\n--- NHẬP THÔNG TIN MỚI (để trống nếu không thay đổi) ---")
        title = input("  Tên sách mới: ").strip()
        author = input("  Tác giả mới: ").strip()
        isbn = input("  ISBN mới: ").strip()
        quantity_str = input("  Số lượng mới: ").strip()
        quantity = int(quantity_str) if quantity_str else None
        return title or None, author or None, isbn or None, quantity

    def input_keyword(self, prompt="  Nhập từ khóa tìm kiếm: "):
        return input(prompt).strip()

    # ==================== READER MENUS ====================
    def show_reader_menu(self):
        self.show_header("QUẢN LÝ ĐỘC GIẢ")
        print()
        print("  1. Xem danh sách độc giả")
        print("  2. Đăng ký độc giả mới")
        print("  3. Sửa thông tin độc giả")
        print("  4. Xóa độc giả")
        print("  5. Xem lịch sử mượn sách")
        print("  0. Quay lại")
        print("=" * 60)
        return input("  Nhập lựa chọn: ").strip()

    def display_readers(self, readers, title="DANH SÁCH ĐỘC GIẢ"):
        self.show_header(title)
        if not readers:
            print("\n  👤 Không có độc giả nào!")
        else:
            print(f"\n  {'Mã':<6} {'Họ tên':<25} {'Email':<30} {'Điện thoại':<12}")
            print("  " + "-" * 73)
            for r in readers:
                print(f"  {r.reader_id:<6} {r.name:<25} {r.email:<30} {r.phone:<12}")
            print("  " + "-" * 73)
            print(f"  Tổng số: {len(readers)} độc giả")
        self.press_enter_to_continue()

    def input_reader_data(self):
        print("\n--- NHẬP THÔNG TIN ĐỘC GIẢ ---")
        reader_id = input("  Mã độc giả: ").strip()
        name = input("  Họ tên: ").strip()
        email = input("  Email: ").strip()
        phone = input("  Điện thoại: ").strip()
        return reader_id, name, email, phone

    def input_reader_update_data(self):
        print("\n--- NHẬP THÔNG TIN MỚI (để trống nếu không thay đổi) ---")
        name = input("  Họ tên mới: ").strip()
        email = input("  Email mới: ").strip()
        phone = input("  Điện thoại mới: ").strip()
        return name or None, email or None, phone or None

    def input_reader_id(self, prompt="  Nhập mã độc giả: "):
        return input(prompt).strip()

    # ==================== TICKET MENUS ====================
    def show_ticket_menu(self):
        self.show_header("QUẢN LÝ MƯỢN/TRẢ SÁCH")
        print()
        print("  1. Xem danh sách phiếu mượn")
        print("  2. Tạo phiếu mượn mới")
        print("  3. Trả sách")
        print("  4. Tra cứu phiếu mượn theo độc giả")
        print("  0. Quay lại")
        print("=" * 60)
        return input("  Nhập lựa chọn: ").strip()

    def display_tickets(self, tickets, title="DANH SÁCH PHIẾU MƯỢN"):
        self.show_header(title)
        if not tickets:
            print("\n  📋 Không có phiếu mượn nào!")
        else:
            print(f"\n  {'Mã PM':<8} {'Độc giả':<10} {'Ngày mượn':<12} {'Hạn trả':<12} {'Ngày trả':<12} {'Trạng thái':<12}")
            print("  " + "-" * 66)
            for t in tickets:
                return_date = t.return_date if t.return_date else "---"
                status = "Đã trả" if t.status == "returned" else "Đang mượn"
                print(f"  {t.ticket_id:<8} {t.reader_id:<10} {t.borrow_date:<12} {t.due_date:<12} {return_date:<12} {status:<12}")
            print("  " + "-" * 66)
            print(f"  Tổng số: {len(tickets)} phiếu")
        self.press_enter_to_continue()

    def input_ticket_data(self):
        print("\n--- NHẬP THÔNG TIN PHIẾU MƯỢN ---")
        ticket_id = input("  Mã phiếu mượn: ").strip()
        reader_id = input("  Mã độc giả: ").strip()
        borrow_date = input("  Ngày mượn (YYYY-MM-DD): ").strip()
        due_date = input("  Hạn trả (YYYY-MM-DD): ").strip()
        book_ids_input = input("  Mã sách (cách nhau bằng dấu phẩy): ").strip()
        book_ids = [b.strip() for b in book_ids_input.split(",") if b.strip()]
        return ticket_id, reader_id, borrow_date, due_date, book_ids

    def input_ticket_id(self, prompt="  Nhập mã phiếu mượn: "):
        return input(prompt).strip()

    def input_return_date(self):
        return input("  Ngày trả (YYYY-MM-DD, để trống = hôm nay): ").strip() or None

    # ==================== MESSAGE DISPLAY ====================
    def show_message(self, message, is_success=True):
        icon = "✅" if is_success else "❌"
        print(f"\n  {icon} {message}")
        self.press_enter_to_continue()

    def show_error(self, message):
        self.show_message(message, is_success=False)