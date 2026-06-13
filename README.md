# 📚 Hệ thống Quản lý Thư viện Mini (Mini Library Management System)

## 1. Giới thiệu

Hệ thống quản lý thư viện mini được xây dựng bằng **Python**, áp dụng kiến trúc **MVC (Model-View-Controller)**.  
Dữ liệu được lưu trữ dưới dạng file JSON, không yêu cầu cài đặt cơ sở dữ liệu.

### Tính năng chính

- **Quản lý Sách**: Thêm, sửa, xóa, tìm kiếm sách trong thư viện.
- **Quản lý Độc giả**: Đăng ký tài khoản, xem lịch sử mượn sách.
- **Quản lý Mượn/Trả**: Tạo phiếu mượn, tự động kiểm tra số lượng sách (thông báo nếu hết sách), cập nhật trạng thái trả sách, tính tiền phạt nếu trễ hạn.
- **Tìm kiếm sách** theo tên, tác giả, ISBN.

---

## 2. Yêu cầu hệ thống

- **Python 3.8+** (đã cài đặt sẵn trên máy)
- Hệ điều hành: Windows / macOS / Linux

Kiểm tra phiên bản Python:

```bash
python --version
```

---

## 3. Cài đặt và chạy ứng dụng

### Bước 1: Clone repository

```bash
git clone <url-repository>
cd TH.Thư viện mini
```

### Bước 2: Chạy ứng dụng

```bash
python main.py
```

Không cần cài đặt thêm thư viện nào khác — tất cả đều là thư viện chuẩn của Python (`json`, `os`, `datetime`).

---

## 4. Cấu trúc thư mục

```
TH.Thư viện mini/
│
├── main.py                     # Entry point của ứng dụng
├── README.md                   # Hướng dẫn cài đặt và sử dụng
├── .gitignore                  # Cấu hình Git ignore
│
├── model/                      # Lớp dữ liệu (Model)
│   ├── __init__.py
│   ├── book.py                 # Lớp Book
│   ├── reader.py               # Lớp Reader
│   └── borrow_ticket.py        # Lớp BorrowTicket
│
├── data/                       # Lưu trữ dữ liệu (Data Access Layer)
│   ├── __init__.py
│   ├── data_store.py           # Đọc/ghi dữ liệu từ file JSON
│   ├── books.json              # Dữ liệu sách
│   ├── readers.json            # Dữ liệu độc giả
│   └── tickets.json            # Dữ liệu phiếu mượn
│
├── controller/                 # Xử lý nghiệp vụ (Controller)
│   ├── __init__.py
│   ├── book_controller.py      # Xử lý sách
│   ├── reader_controller.py    # Xử lý độc giả
│   ├── ticket_controller.py    # Xử lý mượn/trả
│   └── app_controller.py       # Điều phối menu chính
│
└── view/                       # Giao diện người dùng (View)
    ├── __init__.py
    └── console_view.py         # Giao diện console
```

---

## 5. Kiến trúc MVC

| Layer | Vai trò | File chính |
|-------|---------|------------|
| **Model** | Định nghĩa cấu trúc dữ liệu (Book, Reader, BorrowTicket) | `model/*.py` |
| **View** | Giao diện người dùng (console menu) | `view/console_view.py` |
| **Controller** | Xử lý logic nghiệp vụ, điều phối giữa Model và View | `controller/*.py` |
| **Data** | Lưu trữ dữ liệu dưới dạng JSON | `data/data_store.py` |

---

## 6. Hướng dẫn sử dụng

Khi chạy ứng dụng, bạn sẽ thấy menu chính:

```
============================================================
  HỆ THỐNG QUẢN LÝ THƯ VIỆN MINI
============================================================

  1. Quản lý Sách
  2. Quản lý Độc giả
  3. Quản lý Mượn/Trả sách
  4. Tìm kiếm sách
  0. Thoát
============================================================
  Nhập lựa chọn:
```

### 6.1. Quản lý Sách

- **Thêm sách**: Nhập mã sách, tên, tác giả, ISBN, số lượng.
- **Sửa sách**: Nhập mã sách, sau đó nhập thông tin mới (bỏ trống nếu không thay đổi).
- **Xóa sách**: Nhập mã sách cần xóa.
- **Xem danh sách**: Hiển thị tất cả sách trong thư viện.
- **Tìm kiếm**: Tìm theo tên, tác giả hoặc ISBN.

### 6.2. Quản lý Độc giả

- **Đăng ký**: Nhập mã, họ tên, email, số điện thoại.
- **Sửa/Xóa**: Tương tự quản lý sách.
- **Xem lịch sử mượn**: Xem tất cả phiếu mượn của độc giả.

### 6.3. Quản lý Mượn/Trả

- **Tạo phiếu mượn**: Chọn độc giả, sách, nhập ngày mượn và hạn trả.
  - Kiểm tra sách còn số lượng (nếu = 0 sẽ báo hết sách).
  - Tự động giảm số lượng sách khi mượn.
- **Trả sách**: Nhập mã phiếu mượn, hệ thống tự động tính tiền phạt nếu trễ hạn (5,000 VNĐ/ngày).
  - Tự động tăng số lượng sách khi trả.

### 6.4. Tìm kiếm sách

- Tìm kiếm nhanh từ menu chính (không cần vào menu quản lý sách).

---

## 7. Quản lý mã nguồn với Git

### Chiến lược Branching

```
main          ← Chỉ nhận merge từ Pull Request
  ├── feature/manage-books     ← Quản lý sách
  ├── feature/manage-readers   ← Quản lý độc giả
  └── feature/borrow-ticket    ← Quản lý mượn/trả
```

### Các lệnh Git cơ bản

```bash
# Tạo nhánh mới
git checkout -b feature/ten-tinh-nang

# Sau khi hoàn thành tính năng
git add .
git commit -m "Mô tả ngắn gọn về thay đổi"

# Chuyển về main và merge
git checkout main
git merge feature/ten-tinh-nang

# Xóa nhánh đã merge
git branch -d feature/ten-tinh-nang
```

---

## 8. Tác giả

Dự án bài tập môn **Công nghệ Phần mềm**.