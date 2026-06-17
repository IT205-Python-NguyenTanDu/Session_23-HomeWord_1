"""
core/time_estimator.py
Module tính toán thời gian dự kiến đến nơi (ETA) cho các chuyến xe.
"""

from datetime import datetime, timedelta


# Định dạng chuỗi thời gian chuẩn trong hệ thống
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def predict_eta(departure_str: str, distance_km: float, speed: int = 60) -> datetime:
    """
    Dự đoán thời gian đến nơi (ETA) dựa trên giờ khởi hành và khoảng cách.

    Dùng datetime.strptime() và timedelta để tính toán chính xác,
    thay vì ép kiểu chuỗi thủ công như trong legacy code.

    Args:
        departure_str: Chuỗi thời gian khởi hành (định dạng "YYYY-MM-DD HH:MM:SS").
        distance_km:   Khoảng cách vận chuyển tính bằng km.
        speed:         Vận tốc trung bình (km/h), mặc định 60.

    Returns:
        Đối tượng datetime biểu diễn thời điểm dự kiến đến nơi.
    """
    departure_time = datetime.strptime(departure_str, DATETIME_FORMAT)
    hours_needed = distance_km / speed
    eta = departure_time + timedelta(hours=hours_needed)
    return eta
