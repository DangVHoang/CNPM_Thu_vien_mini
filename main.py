#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Hệ thống Quản lý Thư viện Mini
Mini Library Management System
"""
import sys
import io

# Ensure UTF-8 output for Windows console
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
if hasattr(sys.stdin, 'buffer'):
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8', errors='replace')

from data.data_store import DataStore
from controller.book_controller import BookController
from controller.reader_controller import ReaderController
from controller.ticket_controller import TicketController
from controller.app_controller import AppController


def main():
    """Entry point của ứng dụng"""
    # Khởi tạo DataStore (lưu dữ liệu JSON)
    data_store = DataStore()

    # Khởi tạo các Controllers
    book_controller = BookController(data_store)
    reader_controller = ReaderController(data_store)
    ticket_controller = TicketController(data_store)

    # Khởi tạo và chạy ứng dụng
    app = AppController(book_controller, reader_controller, ticket_controller)
    app.run()


if __name__ == "__main__":
    main()