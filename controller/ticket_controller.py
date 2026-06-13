from data.data_store import DataStore
from datetime import datetime, timedelta


class TicketController:
    def __init__(self, data_store: DataStore):
        self.data_store = data_store

    def get_all_tickets(self):
        return self.data_store.load_tickets()

    def create_ticket(self, ticket_id, reader_id, borrow_date, due_date, book_ids):
        """Tạo phiếu mượn"""
        tickets = self.data_store.load_tickets()
        # Check duplicate ticket ID
        for t in tickets:
            if t.ticket_id == ticket_id:
                return False, "Mã phiếu mượn đã tồn tại!"

        from model.borrow_ticket import BorrowTicket
        new_ticket = BorrowTicket(ticket_id, reader_id, borrow_date, due_date)
        for bid in book_ids:
            new_ticket.add_book(bid)
        tickets.append(new_ticket)
        self.data_store.save_tickets(tickets)
        return True, "Tạo phiếu mượn thành công!"

    def return_books(self, ticket_id, return_date=None):
        """Trả sách và cập nhật trạng thái"""
        tickets = self.data_store.load_tickets()
        for t in tickets:
            if t.ticket_id == ticket_id:
                if t.status == "returned":
                    return False, "Phiếu này đã được trả sách trước đó!"

                t.status = "returned"
                t.return_date = return_date or datetime.now().strftime("%Y-%m-%d")
                self.data_store.save_tickets(tickets)

                # Tính tiền phạt nếu trễ hạn
                fine = t.calculate_fine()
                if fine > 0:
                    return True, f"Trả sách thành công! Tiền phạt trễ hạn: {fine:,} VNĐ"
                return True, "Trả sách thành công! Không có tiền phạt."
        return False, "Không tìm thấy phiếu mượn!"

    def find_by_id(self, ticket_id):
        tickets = self.data_store.load_tickets()
        for t in tickets:
            if t.ticket_id == ticket_id:
                return t
        return None

    def get_tickets_by_reader(self, reader_id):
        tickets = self.data_store.load_tickets()
        return [t for t in tickets if t.reader_id == reader_id]