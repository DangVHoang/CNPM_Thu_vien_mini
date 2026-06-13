#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Seed dữ liệu mẫu cho thư viện với nhiều thể loại sách"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

BOOKS_SEED = [
    # === Khoa học máy tính ===
    {"book_id": "B001", "title": "Lập trình Python cơ bản", "author": "Nguyễn Văn A", "isbn": "978-604-1", "quantity": 10, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B002", "title": "Cấu trúc dữ liệu và Giải thuật", "author": "Trần Văn B", "isbn": "978-604-2", "quantity": 8, "category": "Khoa học máy tính", "year": 2022},
    {"book_id": "B003", "title": "Học máy với Python", "author": "Lê Hoàng C", "isbn": "978-604-3", "quantity": 5, "category": "Khoa học máy tính", "year": 2024},
    {"book_id": "B004", "title": "Trí tuệ nhân tạo hiện đại", "author": "Stuart Russell", "isbn": "978-604-4", "quantity": 3, "category": "Khoa học máy tính", "year": 2021},
    {"book_id": "B005", "title": "Hệ điều hành Unix/Linux", "author": "Phạm Minh D", "isbn": "978-604-5", "quantity": 7, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B006", "title": "JavaScript nâng cao", "author": "David Flanagan", "isbn": "978-604-6", "quantity": 6, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B007", "title": "Cơ sở dữ liệu SQL", "author": "Hoàng Văn E", "isbn": "978-604-7", "quantity": 9, "category": "Khoa học máy tính", "year": 2022},

    # === Văn học ===
    {"book_id": "B008", "title": "Truyện Kiều", "author": "Nguyễn Du", "isbn": "978-604-8", "quantity": 15, "category": "Văn học", "year": 1820},
    {"book_id": "B009", "title": "Số đỏ", "author": "Vũ Trọng Phụng", "isbn": "978-604-9", "quantity": 12, "category": "Văn học", "year": 1936},
    {"book_id": "B010", "title": "Chí Phèo", "author": "Nam Cao", "isbn": "978-604-10", "quantity": 15, "category": "Văn học", "year": 1941},
    {"book_id": "B011", "title": "Nhà giả kim", "author": "Paulo Coelho", "isbn": "978-604-11", "quantity": 20, "category": "Văn học", "year": 1988},
    {"book_id": "B012", "title": "Hai vạn dặm dưới đáy biển", "author": "Jules Verne", "isbn": "978-604-12", "quantity": 8, "category": "Văn học", "year": 1870},
    {"book_id": "B013", "title": "Chiến tranh và Hòa bình", "author": "Lev Tolstoy", "isbn": "978-604-13", "quantity": 4, "category": "Văn học", "year": 1869},

    # === Kinh tế - Quản trị ===
    {"book_id": "B014", "title": "Kinh tế học vi mô", "author": "Vũ Kim Dũng", "isbn": "978-604-14", "quantity": 10, "category": "Kinh tế - Quản trị", "year": 2023},
    {"book_id": "B015", "title": "Quản trị nhân sự", "author": "Nguyễn Hữu Lam", "isbn": "978-604-15", "quantity": 7, "category": "Kinh tế - Quản trị", "year": 2022},
    {"book_id": "B016", "title": "Marketing căn bản", "author": "Philip Kotler", "isbn": "978-604-16", "quantity": 12, "category": "Kinh tế - Quản trị", "year": 2020},
    {"book_id": "B017", "title": "Tài chính doanh nghiệp", "author": "Brealey Myers", "isbn": "978-604-17", "quantity": 6, "category": "Kinh tế - Quản trị", "year": 2021},
    {"book_id": "B018", "title": "Khởi nghiệp tinh gọn", "author": "Eric Ries", "isbn": "978-604-18", "quantity": 9, "category": "Kinh tế - Quản trị", "year": 2011},

    # === Khoa học tự nhiên ===
    {"book_id": "B019", "title": "Vật lý đại cương", "author": "Halliday Resnick", "isbn": "978-604-19", "quantity": 8, "category": "Khoa học tự nhiên", "year": 2020},
    {"book_id": "B020", "title": "Hóa học vô cơ", "author": "Nguyễn Đức Vận", "isbn": "978-604-20", "quantity": 6, "category": "Khoa học tự nhiên", "year": 2021},
    {"book_id": "B021", "title": "Toán cao cấp A1", "author": "Nguyễn Đình Trí", "isbn": "978-604-21", "quantity": 15, "category": "Khoa học tự nhiên", "year": 2022},
    {"book_id": "B022", "title": "Xác suất thống kê", "author": "Đặng Hùng Thắng", "isbn": "978-604-22", "quantity": 11, "category": "Khoa học tự nhiên", "year": 2023},
    {"book_id": "B023", "title": "Vũ trụ trong vỏ hạt dẻ", "author": "Stephen Hawking", "isbn": "978-604-23", "quantity": 5, "category": "Khoa học tự nhiên", "year": 2001},

    # === Kỹ thuật - Công nghệ ===
    {"book_id": "B024", "title": "Điện tử cơ bản", "author": "Trần Văn Mão", "isbn": "978-604-24", "quantity": 7, "category": "Kỹ thuật - Công nghệ", "year": 2022},
    {"book_id": "B025", "title": "Vi điều khiển Arduino", "author": "Nguyễn Văn F", "isbn": "978-604-25", "quantity": 8, "category": "Kỹ thuật - Công nghệ", "year": 2023},
    {"book_id": "B026", "title": "Mạng máy tính", "author": "James Kurose", "isbn": "978-604-26", "quantity": 5, "category": "Kỹ thuật - Công nghệ", "year": 2021},
    {"book_id": "B027", "title": "An toàn thông tin", "author": "Nguyễn Văn G", "isbn": "978-604-27", "quantity": 6, "category": "Kỹ thuật - Công nghệ", "year": 2024},

    # === Lịch sử - Địa lý ===
    {"book_id": "B028", "title": "Đại Việt sử ký toàn thư", "author": "Ngô Sĩ Liên", "isbn": "978-604-28", "quantity": 4, "category": "Lịch sử - Địa lý", "year": 1479},
    {"book_id": "B029", "title": "Việt Nam sử lược", "author": "Trần Trọng Kim", "isbn": "978-604-29", "quantity": 10, "category": "Lịch sử - Địa lý", "year": 1920},
    {"book_id": "B030", "title": "Lịch sử thế giới", "author": "Nguyễn Hiến Lê", "isbn": "978-604-30", "quantity": 6, "category": "Lịch sử - Địa lý", "year": 1955},
    {"book_id": "B031", "title": "Địa lý tự nhiên Việt Nam", "author": "Lê Bá Thảo", "isbn": "978-604-31", "quantity": 7, "category": "Lịch sử - Địa lý", "year": 2020},

    # === Ngoại ngữ ===
    {"book_id": "B032", "title": "English Grammar in Use", "author": "Raymond Murphy", "isbn": "978-604-32", "quantity": 20, "category": "Ngoại ngữ", "year": 2019},
    {"book_id": "B033", "title": "Tiếng Trung giao tiếp", "author": "Mã Lương", "isbn": "978-604-33", "quantity": 10, "category": "Ngoại ngữ", "year": 2022},
    {"book_id": "B034", "title": "TOEIC 900+", "author": "Lê Văn H", "isbn": "978-604-34", "quantity": 8, "category": "Ngoại ngữ", "year": 2023},

    # === Tâm lý - Kỹ năng sống ===
    {"book_id": "B035", "title": "Đắc nhân tâm", "author": "Dale Carnegie", "isbn": "978-604-35", "quantity": 25, "category": "Tâm lý - Kỹ năng sống", "year": 1936},
    {"book_id": "B036", "title": "Tuổi trẻ đáng giá bao nhiêu", "author": "Rosie Nguyễn", "isbn": "978-604-36", "quantity": 12, "category": "Tâm lý - Kỹ năng sống", "year": 2020},
    {"book_id": "B037", "title": "7 thói quen của người thành đạt", "author": "Stephen Covey", "isbn": "978-604-37", "quantity": 10, "category": "Tâm lý - Kỹ năng sống", "year": 1989},
    {"book_id": "B038", "title": "Tôi tài giỏi bạn cũng thế", "author": "Adam Khoo", "isbn": "978-604-38", "quantity": 15, "category": "Tâm lý - Kỹ năng sống", "year": 2008},

    # === Thiếu nhi ===
    {"book_id": "B039", "title": "Dế mèn phiêu lưu ký", "author": "Tô Hoài", "isbn": "978-604-39", "quantity": 18, "category": "Thiếu nhi", "year": 1941},
    {"book_id": "B040", "title": "Hoàng tử bé", "author": "Antoine de Saint-Exupéry", "isbn": "978-604-40", "quantity": 20, "category": "Thiếu nhi", "year": 1943},
    {"book_id": "B041", "title": "Conan thám tử", "author": "Gosho Aoyama", "isbn": "978-604-41", "quantity": 15, "category": "Thiếu nhi", "year": 1994},
    {"book_id": "B042", "title": "Kính vạn hoa", "author": "Nguyễn Nhật Ánh", "isbn": "978-604-42", "quantity": 14, "category": "Thiếu nhi", "year": 1998},
]

READERS_SEED = [
    {"reader_id": "R001", "name": "Nguyễn Văn An", "email": "an.nguyen@email.com", "phone": "0901111111"},
    {"reader_id": "R002", "name": "Trần Thị Bình", "email": "binh.tran@email.com", "phone": "0902222222"},
    {"reader_id": "R003", "name": "Lê Hoàng Cường", "email": "cuong.le@email.com", "phone": "0903333333"},
    {"reader_id": "R004", "name": "Phạm Minh Đức", "email": "duc.pham@email.com", "phone": "0904444444"},
    {"reader_id": "R005", "name": "Hoàng Thị Mai", "email": "mai.hoang@email.com", "phone": "0905555555"},
    {"reader_id": "R006", "name": "Võ Văn Phúc", "email": "phuc.vo@email.com", "phone": "0906666666"},
    {"reader_id": "R007", "name": "Đặng Thị Quyên", "email": "quyen.dang@email.com", "phone": "0907777777"},
    {"reader_id": "R008", "name": "Bùi Quang Sơn", "email": "son.bui@email.com", "phone": "0908888888"},
]


def seed_data():
    """Seed dữ liệu mẫu vào các file JSON"""
    os.makedirs(DATA_DIR, exist_ok=True)

    # Ghi books.json
    books_path = os.path.join(DATA_DIR, "books.json")
    with open(books_path, "w", encoding="utf-8") as f:
        json.dump(BOOKS_SEED, f, ensure_ascii=False, indent=2)
    print(f"✅ Seeded {len(BOOKS_SEED)} books → {books_path}")

    # Ghi readers.json
    readers_path = os.path.join(DATA_DIR, "readers.json")
    with open(readers_path, "w", encoding="utf-8") as f:
        json.dump(READERS_SEED, f, ensure_ascii=False, indent=2)
    print(f"✅ Seeded {len(READERS_SEED)} readers → {readers_path}")

    # Ghi tickets.json (rỗng)
    tickets_path = os.path.join(DATA_DIR, "tickets.json")
    with open(tickets_path, "w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)
    print(f"✅ Cleared tickets → {tickets_path}")

    # Đếm số thể loại
    categories = set(b["category"] for b in BOOKS_SEED)
    print(f"\n📊 Thống kê:")
    print(f"   - {len(BOOKS_SEED)} cuốn sách")
    print(f"   - {len(categories)} thể loại: {', '.join(sorted(categories))}")
    print(f"   - {len(READERS_SEED)} độc giả")


if __name__ == "__main__":
    seed_data()