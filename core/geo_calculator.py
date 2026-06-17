"""
core/geo_calculator.py
Module tính toán khoảng cách địa lý chính xác theo công thức Haversine.
"""

# Import tường minh: chỉ lấy đúng những hàm cần dùng
from math import radians, sin, cos, sqrt, asin


# Bán kính Trái Đất trung bình (km)
EARTH_RADIUS_KM = 6371.0


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Tính khoảng cách đường chim bay giữa hai tọa độ GPS (km).

    Sử dụng công thức Haversine — chính xác hơn nhiều so với
    phép tính Pythagorean thô sơ trong legacy code.

    Args:
        lat1: Vĩ độ điểm xuất phát (độ thập phân).
        lon1: Kinh độ điểm xuất phát (độ thập phân).
        lat2: Vĩ độ điểm đến (độ thập phân).
        lon2: Kinh độ điểm đến (độ thập phân).

    Returns:
        Khoảng cách tính bằng km (float).
    """
    # Chuyển đổi từ độ sang radian
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    # Công thức Haversine
    a = sin(delta_lat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(delta_lon / 2) ** 2
    c = 2 * asin(sqrt(a))

    return EARTH_RADIUS_KM * c
