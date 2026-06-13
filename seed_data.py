#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Seed dữ liệu mẫu cho thư viện với 100+ cuốn sách"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

BOOKS_SEED = [
    # ==================== Khoa học máy tính ====================
    {"book_id": "B001", "title": "Lập trình Python cơ bản", "author": "Nguyễn Văn A", "isbn": "978-604-1", "quantity": 10, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B002", "title": "Cấu trúc dữ liệu và Giải thuật", "author": "Trần Văn B", "isbn": "978-604-2", "quantity": 8, "category": "Khoa học máy tính", "year": 2022},
    {"book_id": "B003", "title": "Học máy với Python", "author": "Lê Hoàng C", "isbn": "978-604-3", "quantity": 5, "category": "Khoa học máy tính", "year": 2024},
    {"book_id": "B004", "title": "Trí tuệ nhân tạo hiện đại", "author": "Stuart Russell", "isbn": "978-604-4", "quantity": 3, "category": "Khoa học máy tính", "year": 2021},
    {"book_id": "B005", "title": "Hệ điều hành Unix/Linux", "author": "Phạm Minh D", "isbn": "978-604-5", "quantity": 7, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B006", "title": "JavaScript nâng cao", "author": "David Flanagan", "isbn": "978-604-6", "quantity": 6, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B007", "title": "Cơ sở dữ liệu SQL", "author": "Hoàng Văn E", "isbn": "978-604-7", "quantity": 9, "category": "Khoa học máy tính", "year": 2022},
    {"book_id": "B043", "title": "Java lập trình hướng đối tượng", "author": "Nguyễn Minh Tuấn", "isbn": "978-604-43", "quantity": 7, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B044", "title": "ReactJS và Redux trong thực tế", "author": "Trần Duy Thanh", "isbn": "978-604-44", "quantity": 6, "category": "Khoa học máy tính", "year": 2024},
    {"book_id": "B045", "title": "Node.js xây dựng ứng dụng web", "author": "Lê Văn Hoàng", "isbn": "978-604-45", "quantity": 5, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B046", "title": "Docker và Kubernetes", "author": "Phạm Quang Huy", "isbn": "978-604-46", "quantity": 4, "category": "Khoa học máy tính", "year": 2024},
    {"book_id": "B047", "title": "DevOps thực hành", "author": "Nguyễn Đức Anh", "isbn": "978-604-47", "quantity": 6, "category": "Khoa học máy tính", "year": 2023},
    {"book_id": "B048", "title": "Bảo mật ứng dụng web", "author": "Trần Minh Quang", "isbn": "978-604-48", "quantity": 5, "category": "Khoa học máy tính", "year": 2022},
    {"book_id": "B049", "title": "Machine Learning cơ bản", "author": "Andrew Ng", "isbn": "978-604-49", "quantity": 8, "category": "Khoa học máy tính", "year": 2020},
    {"book_id": "B050", "title": "Deep Learning với TensorFlow", "author": "François Chollet", "isbn": "978-604-50", "quantity": 4, "category": "Khoa học máy tính", "year": 2024},

    # ==================== Văn học ====================
    {"book_id": "B008", "title": "Truyện Kiều", "author": "Nguyễn Du", "isbn": "978-604-8", "quantity": 15, "category": "Văn học", "year": 1820},
    {"book_id": "B009", "title": "Số đỏ", "author": "Vũ Trọng Phụng", "isbn": "978-604-9", "quantity": 12, "category": "Văn học", "year": 1936},
    {"book_id": "B010", "title": "Chí Phèo", "author": "Nam Cao", "isbn": "978-604-10", "quantity": 15, "category": "Văn học", "year": 1941},
    {"book_id": "B011", "title": "Nhà giả kim", "author": "Paulo Coelho", "isbn": "978-604-11", "quantity": 20, "category": "Văn học", "year": 1988},
    {"book_id": "B012", "title": "Hai vạn dặm dưới đáy biển", "author": "Jules Verne", "isbn": "978-604-12", "quantity": 8, "category": "Văn học", "year": 1870},
    {"book_id": "B013", "title": "Chiến tranh và Hòa bình", "author": "Lev Tolstoy", "isbn": "978-604-13", "quantity": 4, "category": "Văn học", "year": 1869},
    {"book_id": "B051", "title": "Tắt đèn", "author": "Ngô Tất Tố", "isbn": "978-604-51", "quantity": 10, "category": "Văn học", "year": 1939},
    {"book_id": "B052", "title": "Lão Hạc", "author": "Nam Cao", "isbn": "978-604-52", "quantity": 12, "category": "Văn học", "year": 1943},
    {"book_id": "B053", "title": "Romeo và Juliet", "author": "William Shakespeare", "isbn": "978-604-53", "quantity": 7, "category": "Văn học", "year": 1597},
    {"book_id": "B054", "title": "Sherlock Holmes", "author": "Arthur Conan Doyle", "isbn": "978-604-54", "quantity": 9, "category": "Văn học", "year": 1887},
    {"book_id": "B055", "title": "Tam quốc diễn nghĩa", "author": "La Quán Trung", "isbn": "978-604-55", "quantity": 6, "category": "Văn học", "year": 1400},
    {"book_id": "B056", "title": "Tây du ký", "author": "Ngô Thừa Ân", "isbn": "978-604-56", "quantity": 8, "category": "Văn học", "year": 1592},
    {"book_id": "B057", "title": "Đồi gió hú", "author": "Emily Brontë", "isbn": "978-604-57", "quantity": 5, "category": "Văn học", "year": 1847},
    {"book_id": "B058", "title": "Bố già", "author": "Mario Puzo", "isbn": "978-604-58", "quantity": 7, "category": "Văn học", "year": 1969},
    {"book_id": "B059", "title": "Mắt biếc", "author": "Nguyễn Nhật Ánh", "isbn": "978-604-59", "quantity": 15, "category": "Văn học", "year": 1990},

    # ==================== Kinh tế - Quản trị ====================
    {"book_id": "B014", "title": "Kinh tế học vi mô", "author": "Vũ Kim Dũng", "isbn": "978-604-14", "quantity": 10, "category": "Kinh tế - Quản trị", "year": 2023},
    {"book_id": "B015", "title": "Quản trị nhân sự", "author": "Nguyễn Hữu Lam", "isbn": "978-604-15", "quantity": 7, "category": "Kinh tế - Quản trị", "year": 2022},
    {"book_id": "B016", "title": "Marketing căn bản", "author": "Philip Kotler", "isbn": "978-604-16", "quantity": 12, "category": "Kinh tế - Quản trị", "year": 2020},
    {"book_id": "B017", "title": "Tài chính doanh nghiệp", "author": "Brealey Myers", "isbn": "978-604-17", "quantity": 6, "category": "Kinh tế - Quản trị", "year": 2021},
    {"book_id": "B018", "title": "Khởi nghiệp tinh gọn", "author": "Eric Ries", "isbn": "978-604-18", "quantity": 9, "category": "Kinh tế - Quản trị", "year": 2011},
    {"book_id": "B060", "title": "Quản trị chiến lược", "author": "Fred R. David", "isbn": "978-604-60", "quantity": 5, "category": "Kinh tế - Quản trị", "year": 2022},
    {"book_id": "B061", "title": "Kinh tế lượng cơ bản", "author": "Damodar Gujarati", "isbn": "978-604-61", "quantity": 6, "category": "Kinh tế - Quản trị", "year": 2020},
    {"book_id": "B062", "title": "Quản lý dự án", "author": "Harold Kerzner", "isbn": "978-604-62", "quantity": 7, "category": "Kinh tế - Quản trị", "year": 2021},
    {"book_id": "B063", "title": "Kinh tế vĩ mô", "author": "Paul Krugman", "isbn": "978-604-63", "quantity": 8, "category": "Kinh tế - Quản trị", "year": 2021},
    {"book_id": "B064", "title": "Kế toán tài chính", "author": "Nguyễn Việt", "isbn": "978-604-64", "quantity": 7, "category": "Kinh tế - Quản trị", "year": 2023},
    {"book_id": "B065", "title": "Quản trị thương hiệu", "author": "Lê Đăng Lăng", "isbn": "978-604-65", "quantity": 5, "category": "Kinh tế - Quản trị", "year": 2022},

    # ==================== Khoa học tự nhiên ====================
    {"book_id": "B019", "title": "Vật lý đại cương", "author": "Halliday Resnick", "isbn": "978-604-19", "quantity": 8, "category": "Khoa học tự nhiên", "year": 2020},
    {"book_id": "B020", "title": "Hóa học vô cơ", "author": "Nguyễn Đức Vận", "isbn": "978-604-20", "quantity": 6, "category": "Khoa học tự nhiên", "year": 2021},
    {"book_id": "B021", "title": "Toán cao cấp A1", "author": "Nguyễn Đình Trí", "isbn": "978-604-21", "quantity": 15, "category": "Khoa học tự nhiên", "year": 2022},
    {"book_id": "B022", "title": "Xác suất thống kê", "author": "Đặng Hùng Thắng", "isbn": "978-604-22", "quantity": 11, "category": "Khoa học tự nhiên", "year": 2023},
    {"book_id": "B023", "title": "Vũ trụ trong vỏ hạt dẻ", "author": "Stephen Hawking", "isbn": "978-604-23", "quantity": 5, "category": "Khoa học tự nhiên", "year": 2001},
    {"book_id": "B066", "title": "Sinh học phân tử", "author": "James Watson", "isbn": "978-604-66", "quantity": 5, "category": "Khoa học tự nhiên", "year": 2020},
    {"book_id": "B067", "title": "Di truyền học đại cương", "author": "Phạm Thành Hổ", "isbn": "978-604-67", "quantity": 6, "category": "Khoa học tự nhiên", "year": 2021},
    {"book_id": "B068", "title": "Toán rời rạc", "author": "Nguyễn Văn Quang", "isbn": "978-604-68", "quantity": 8, "category": "Khoa học tự nhiên", "year": 2022},
    {"book_id": "B069", "title": "Vật lý lượng tử", "author": "Lê Văn Trung", "isbn": "978-604-69", "quantity": 4, "category": "Khoa học tự nhiên", "year": 2023},
    {"book_id": "B070", "title": "Hóa hữu cơ", "author": "Nguyễn Minh Đạo", "isbn": "978-604-70", "quantity": 7, "category": "Khoa học tự nhiên", "year": 2021},
    {"book_id": "B071", "title": "Đại số tuyến tính", "author": "Trần Văn Hạo", "isbn": "978-604-71", "quantity": 12, "category": "Khoa học tự nhiên", "year": 2022},

    # ==================== Kỹ thuật - Công nghệ ====================
    {"book_id": "B024", "title": "Điện tử cơ bản", "author": "Trần Văn Mão", "isbn": "978-604-24", "quantity": 7, "category": "Kỹ thuật - Công nghệ", "year": 2022},
    {"book_id": "B025", "title": "Vi điều khiển Arduino", "author": "Nguyễn Văn F", "isbn": "978-604-25", "quantity": 8, "category": "Kỹ thuật - Công nghệ", "year": 2023},
    {"book_id": "B026", "title": "Mạng máy tính", "author": "James Kurose", "isbn": "978-604-26", "quantity": 5, "category": "Kỹ thuật - Công nghệ", "year": 2021},
    {"book_id": "B027", "title": "An toàn thông tin", "author": "Nguyễn Văn G", "isbn": "978-604-27", "quantity": 6, "category": "Kỹ thuật - Công nghệ", "year": 2024},
    {"book_id": "B072", "title": "Kỹ thuật Robot", "author": "Phạm Văn Hùng", "isbn": "978-604-72", "quantity": 5, "category": "Kỹ thuật - Công nghệ", "year": 2023},
    {"book_id": "B073", "title": "Năng lượng tái tạo", "author": "Nguyễn Quốc Dũng", "isbn": "978-604-73", "quantity": 6, "category": "Kỹ thuật - Công nghệ", "year": 2022},
    {"book_id": "B074", "title": "IoT và Ứng dụng", "author": "Trần Hoàng Vũ", "isbn": "978-604-74", "quantity": 7, "category": "Kỹ thuật - Công nghệ", "year": 2024},
    {"book_id": "B075", "title": "Cơ học kỹ thuật", "author": "Nguyễn Văn Đạo", "isbn": "978-604-75", "quantity": 6, "category": "Kỹ thuật - Công nghệ", "year": 2021},
    {"book_id": "B076", "title": "Xử lý tín hiệu số", "author": "Phạm Văn Bình", "isbn": "978-604-76", "quantity": 5, "category": "Kỹ thuật - Công nghệ", "year": 2022},
    {"book_id": "B077", "title": "Kiến trúc máy tính", "author": "David Patterson", "isbn": "978-604-77", "quantity": 6, "category": "Kỹ thuật - Công nghệ", "year": 2020},

    # ==================== Lịch sử - Địa lý ====================
    {"book_id": "B028", "title": "Đại Việt sử ký toàn thư", "author": "Ngô Sĩ Liên", "isbn": "978-604-28", "quantity": 4, "category": "Lịch sử - Địa lý", "year": 1479},
    {"book_id": "B029", "title": "Việt Nam sử lược", "author": "Trần Trọng Kim", "isbn": "978-604-29", "quantity": 10, "category": "Lịch sử - Địa lý", "year": 1920},
    {"book_id": "B030", "title": "Lịch sử thế giới", "author": "Nguyễn Hiến Lê", "isbn": "978-604-30", "quantity": 6, "category": "Lịch sử - Địa lý", "year": 1955},
    {"book_id": "B031", "title": "Địa lý tự nhiên Việt Nam", "author": "Lê Bá Thảo", "isbn": "978-604-31", "quantity": 7, "category": "Lịch sử - Địa lý", "year": 2020},
    {"book_id": "B078", "title": "Hoàng Sa - Trường Sa", "author": "Nguyễn Văn Huy", "isbn": "978-604-78", "quantity": 8, "category": "Lịch sử - Địa lý", "year": 2022},
    {"book_id": "B079", "title": "Lịch sử Việt Nam hiện đại", "author": "Dương Trung Quốc", "isbn": "978-604-79", "quantity": 6, "category": "Lịch sử - Địa lý", "year": 2021},
    {"book_id": "B080", "title": "Các nền văn minh thế giới", "author": "Vũ Dương Ninh", "isbn": "978-604-80", "quantity": 5, "category": "Lịch sử - Địa lý", "year": 2020},
    {"book_id": "B081", "title": "Địa lý kinh tế Việt Nam", "author": "Nguyễn Minh Tuệ", "isbn": "978-604-81", "quantity": 7, "category": "Lịch sử - Địa lý", "year": 2023},

    # ==================== Ngoại ngữ ====================
    {"book_id": "B032", "title": "English Grammar in Use", "author": "Raymond Murphy", "isbn": "978-604-32", "quantity": 20, "category": "Ngoại ngữ", "year": 2019},
    {"book_id": "B033", "title": "Tiếng Trung giao tiếp", "author": "Mã Lương", "isbn": "978-604-33", "quantity": 10, "category": "Ngoại ngữ", "year": 2022},
    {"book_id": "B034", "title": "TOEIC 900+", "author": "Lê Văn H", "isbn": "978-604-34", "quantity": 8, "category": "Ngoại ngữ", "year": 2023},
    {"book_id": "B082", "title": "Tiếng Nhật Minna No Nihongo", "author": "Tsuruo Yoshiko", "isbn": "978-604-82", "quantity": 12, "category": "Ngoại ngữ", "year": 2021},
    {"book_id": "B083", "title": "IELTS Writing Task 2", "author": "Simon Corcoran", "isbn": "978-604-83", "quantity": 15, "category": "Ngoại ngữ", "year": 2023},
    {"book_id": "B084", "title": "Tiếng Hàn sơ cấp", "author": "Lê Đăng Hoàng", "isbn": "978-604-84", "quantity": 8, "category": "Ngoại ngữ", "year": 2022},
    {"book_id": "B085", "title": "French for Beginners", "author": "Dylane Moreau", "isbn": "978-604-85", "quantity": 6, "category": "Ngoại ngữ", "year": 2021},
    {"book_id": "B086", "title": "Tiếng Đức cấp tốc", "author": "Nguyễn Thị Hương", "isbn": "978-604-86", "quantity": 5, "category": "Ngoại ngữ", "year": 2023},

    # ==================== Tâm lý - Kỹ năng sống ====================
    {"book_id": "B035", "title": "Đắc nhân tâm", "author": "Dale Carnegie", "isbn": "978-604-35", "quantity": 25, "category": "Tâm lý - Kỹ năng sống", "year": 1936},
    {"book_id": "B036", "title": "Tuổi trẻ đáng giá bao nhiêu", "author": "Rosie Nguyễn", "isbn": "978-604-36", "quantity": 12, "category": "Tâm lý - Kỹ năng sống", "year": 2020},
    {"book_id": "B037", "title": "7 thói quen của người thành đạt", "author": "Stephen Covey", "isbn": "978-604-37", "quantity": 10, "category": "Tâm lý - Kỹ năng sống", "year": 1989},
    {"book_id": "B038", "title": "Tôi tài giỏi bạn cũng thế", "author": "Adam Khoo", "isbn": "978-604-38", "quantity": 15, "category": "Tâm lý - Kỹ năng sống", "year": 2008},
    {"book_id": "B087", "title": "Tư duy nhanh và chậm", "author": "Daniel Kahneman", "isbn": "978-604-87", "quantity": 7, "category": "Tâm lý - Kỹ năng sống", "year": 2011},
    {"book_id": "B088", "title": "Sức mạnh của thói quen", "author": "Charles Duhigg", "isbn": "978-604-88", "quantity": 8, "category": "Tâm lý - Kỹ năng sống", "year": 2012},
    {"book_id": "B089", "title": "Tâm lý học tội phạm", "author": "Robert Ressler", "isbn": "978-604-89", "quantity": 5, "category": "Tâm lý - Kỹ năng sống", "year": 2019},
    {"book_id": "B090", "title": "Nghệ thuật giao tiếp", "author": "Nguyễn Văn A", "isbn": "978-604-90", "quantity": 10, "category": "Tâm lý - Kỹ năng sống", "year": 2023},
    {"book_id": "B091", "title": "Atomic Habits", "author": "James Clear", "isbn": "978-604-91", "quantity": 18, "category": "Tâm lý - Kỹ năng sống", "year": 2018},

    # ==================== Thiếu nhi ====================
    {"book_id": "B039", "title": "Dế mèn phiêu lưu ký", "author": "Tô Hoài", "isbn": "978-604-39", "quantity": 18, "category": "Thiếu nhi", "year": 1941},
    {"book_id": "B040", "title": "Hoàng tử bé", "author": "Antoine de Saint-Exupéry", "isbn": "978-604-40", "quantity": 20, "category": "Thiếu nhi", "year": 1943},
    {"book_id": "B041", "title": "Conan thám tử", "author": "Gosho Aoyama", "isbn": "978-604-41", "quantity": 15, "category": "Thiếu nhi", "year": 1994},
    {"book_id": "B042", "title": "Kính vạn hoa", "author": "Nguyễn Nhật Ánh", "isbn": "978-604-42", "quantity": 14, "category": "Thiếu nhi", "year": 1998},
    {"book_id": "B092", "title": "Harry Potter và Hòn đá phù thủy", "author": "J.K. Rowling", "isbn": "978-604-92", "quantity": 12, "category": "Thiếu nhi", "year": 1997},
    {"book_id": "B093", "title": "One Piece tập 1", "author": "Eiichiro Oda", "isbn": "978-604-93", "quantity": 20, "category": "Thiếu nhi", "year": 1997},
    {"book_id": "B094", "title": "Naruto tập 1", "author": "Masashi Kishimoto", "isbn": "978-604-94", "quantity": 18, "category": "Thiếu nhi", "year": 1999},
    {"book_id": "B095", "title": "Doraemon truyện ngắn", "author": "Fujiko F. Fujio", "isbn": "978-604-95", "quantity": 25, "category": "Thiếu nhi", "year": 1974},
    {"book_id": "B096", "title": "Alô bác sĩ", "author": "Phạm Văn Đà", "isbn": "978-604-96", "quantity": 10, "category": "Thiếu nhi", "year": 2020},
    {"book_id": "B097", "title": "Thám tử lừng danh Conan", "author": "Gosho Aoyama", "isbn": "978-604-97", "quantity": 15, "category": "Thiếu nhi", "year": 1994},

    # ==================== Y học - Sức khỏe ====================
    {"book_id": "B098", "title": "Y học thường thức", "author": "Nguyễn Văn K", "isbn": "978-604-98", "quantity": 8, "category": "Y học - Sức khỏe", "year": 2023},
    {"book_id": "B099", "title": "Dinh dưỡng học", "author": "Lê Thị Hợp", "isbn": "978-604-99", "quantity": 7, "category": "Y học - Sức khỏe", "year": 2022},
    {"book_id": "B100", "title": "Dược lý học", "author": "Nguyễn Văn L", "isbn": "978-604-100", "quantity": 5, "category": "Y học - Sức khỏe", "year": 2021},
    {"book_id": "B101", "title": "Giải phẫu người", "author": "Frank H. Netter", "isbn": "978-604-101", "quantity": 4, "category": "Y học - Sức khỏe", "year": 2020},
    {"book_id": "B102", "title": "Sức khỏe tâm thần", "author": "Trần Văn M", "isbn": "978-604-102", "quantity": 6, "category": "Y học - Sức khỏe", "year": 2023},

    # ==================== Nghệ thuật ====================
    {"book_id": "B103", "title": "Lịch sử mỹ thuật", "author": "Nguyễn Đăng Mạnh", "isbn": "978-604-103", "quantity": 5, "category": "Nghệ thuật", "year": 2020},
    {"book_id": "B104", "title": "Âm nhạc cơ bản", "author": "Đỗ Dũng", "isbn": "978-604-104", "quantity": 7, "category": "Nghệ thuật", "year": 2022},
    {"book_id": "B105", "title": "Nhiếp ảnh từ A-Z", "author": "Scott Kelby", "isbn": "978-604-105", "quantity": 6, "category": "Nghệ thuật", "year": 2023},
    {"book_id": "B106", "title": "Thiết kế đồ họa", "author": "Nguyễn Văn N", "isbn": "978-604-106", "quantity": 8, "category": "Nghệ thuật", "year": 2023},
    {"book_id": "B107", "title": "Hội họa đương đại", "author": "Lê Văn H", "isbn": "978-604-107", "quantity": 4, "category": "Nghệ thuật", "year": 2021},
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
    {"reader_id": "R009", "name": "Đỗ Ngọc Hà", "email": "ha.dongoc@email.com", "phone": "0909999999"},
    {"reader_id": "R010", "name": "Phan Văn Tài", "email": "tai.phan@email.com", "phone": "0910000000"},
]


def seed_data():
    """Seed dữ liệu mẫu vào các file JSON"""
    os.makedirs(DATA_DIR, exist_ok=True)
    
    books_path = os.path.join(DATA_DIR, "books.json")
    with open(books_path, "w", encoding="utf-8") as f:
        json.dump(BOOKS_SEED, f, ensure_ascii=False, indent=2)
    print(f"Seeded {len(BOOKS_SEED)} books -> {books_path}")

    readers_path = os.path.join(DATA_DIR, "readers.json")
    with open(readers_path, "w", encoding="utf-8") as f:
        json.dump(READERS_SEED, f, ensure_ascii=False, indent=2)
    print(f"Seeded {len(READERS_SEED)} readers -> {readers_path}")

    tickets_path = os.path.join(DATA_DIR, "tickets.json")
    with open(tickets_path, "w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)
    print(f"Cleared tickets -> {tickets_path}")

    categories = set(b["category"] for b in BOOKS_SEED)
    total_qty = sum(b["quantity"] for b in BOOKS_SEED)
    print(f"\nThong ke:")
    print(f"   - {len(BOOKS_SEED)} cuon sach")
    print(f"   - {total_qty} ban sao")
    print(f"   - {len(categories)} the loai: {', '.join(sorted(categories))}")
    print(f"   - {len(READERS_SEED)} doc gia")


if __name__ == "__main__":
    seed_data()