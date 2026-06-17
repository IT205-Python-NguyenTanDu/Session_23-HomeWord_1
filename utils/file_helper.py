"""
utils/file_helper.py
Module hỗ trợ xử lý file và thư mục trên hệ thống.
"""

import os


def create_log_dir(dir_name: str) -> bool:
    """
    Tạo thư mục lưu trữ log hành trình nếu chưa tồn tại.

    Sử dụng os.path.exists() để kiểm tra trước khi tạo,
    tránh FileExistsError khi chạy lần thứ 2 trở đi.

    Args:
        dir_name: Tên (hoặc đường dẫn) thư mục cần tạo.

    Returns:
        True nếu thư mục đã sẵn sàng (tạo mới hoặc đã tồn tại).
        False nếu có lỗi không mong muốn.
    """
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
    return True
