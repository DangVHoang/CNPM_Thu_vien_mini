from data.data_store import DataStore


class ReaderController:
    def __init__(self, data_store: DataStore):
        self.data_store = data_store

    def get_all_readers(self):
        return self.data_store.load_readers()

    def register_reader(self, reader_id, name, email, phone):
        readers = self.data_store.load_readers()
        for r in readers:
            if r.reader_id == reader_id:
                return False, "Mã độc giả đã tồn tại!"
            if r.email == email:
                return False, "Email đã được đăng ký!"
        from model.reader import Reader
        new_reader = Reader(reader_id, name, email, phone)
        readers.append(new_reader)
        self.data_store.save_readers(readers)
        return True, "Đăng ký độc giả thành công!"

    def update_reader(self, reader_id, name=None, email=None, phone=None):
        readers = self.data_store.load_readers()
        for r in readers:
            if r.reader_id == reader_id:
                if name is not None:
                    r.name = name
                if email is not None:
                    r.email = email
                if phone is not None:
                    r.phone = phone
                self.data_store.save_readers(readers)
                return True, "Cập nhật độc giả thành công!"
        return False, "Không tìm thấy độc giả!"

    def delete_reader(self, reader_id):
        readers = self.data_store.load_readers()
        for i, r in enumerate(readers):
            if r.reader_id == reader_id:
                readers.pop(i)
                self.data_store.save_readers(readers)
                return True, "Xóa độc giả thành công!"
        return False, "Không tìm thấy độc giả!"

    def search_readers(self, keyword):
        readers = self.data_store.load_readers()
        keyword = keyword.lower()
        results = []
        for r in readers:
            if (keyword in r.name.lower() or keyword in r.email.lower()):
                results.append(r)
        return results

    def find_by_id(self, reader_id):
        readers = self.data_store.load_readers()
        for r in readers:
            if r.reader_id == reader_id:
                return r
        return None

    def get_borrow_history(self, reader_id, ticket_controller):
        """Lấy lịch sử mượn sách của độc giả"""
        tickets = ticket_controller.get_all_tickets()
        history = []
        for t in tickets:
            if t.reader_id == reader_id:
                history.append(t)
        return history