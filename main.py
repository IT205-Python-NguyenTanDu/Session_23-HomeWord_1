"""
main.py - Điểm thực thi chính của hệ thống Điều phối Rikkei Logistics.

Import tường minh từ các package nội bộ:
  - utils.file_helper : xử lý thư mục log
  - core.geo_calculator : tính khoảng cách Haversine
  - core.time_estimator : tính ETA
"""

from datetime import datetime

from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta, DATETIME_FORMAT

# ---------------------------------------------------------------------------
# Dữ liệu giả lập các chuyến xe đẩy về từ tổng đài
# ---------------------------------------------------------------------------
shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285, "from_lon": 105.8542,
        "to_lat": 10.8231,  "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00",
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285, "from_lon": 105.8542,
        "to_lat": 16.0544,  "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00",
    },
]

# ---------------------------------------------------------------------------
# Khởi động hệ thống
# ---------------------------------------------------------------------------
print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình...", end=" ")
create_log_dir("logs")
print("Thành công.")
print("-" * 75)

# ---------------------------------------------------------------------------
# Xử lý từng chuyến xe
# ---------------------------------------------------------------------------
for shipment in shipments:
    ship_id  = shipment["id"]
    distance = calculate_distance(
        shipment["from_lat"], shipment["from_lon"],
        shipment["to_lat"],   shipment["to_lon"],
    )
    eta      = predict_eta(shipment["depart"], distance)
    deadline = datetime.strptime(shipment["deadline"], DATETIME_FORMAT)

    # Xác định trạng thái giao hàng
    if eta <= deadline:
        status = "🟢 AN TOÀN (Kịp tiến độ trước deadline)"
    else:
        deadline_time_str = deadline.strftime("%H:%M:%S")
        status = f"🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_time_str})"

    print(f"[CHUYẾN XE {ship_id}]")
    print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
    print(f" + Thời gian khởi hành:    {shipment['depart']}")
    print(f" + Dự kiến cập bến (ETA):  {eta.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" + Trạng thái: {status}")
    print()

print("=" * 56)
