# Hệ Thống Đếm Người Thời Gian Thực Sử Dụng PySpark RDD và MediaPipe

Dự án này xây dựng một hệ thống xử lý dữ liệu lớn (Big Data) thời gian thực nhằm phát hiện và đếm số lượng người trong khung hình camera. Hệ thống ứng dụng kiến trúc phân tán với **PySpark Streaming** để xử lý luồng dữ liệu mạng và **MediaPipe** (mô hình EfficientDet-Lite0) để nhận diện đối tượng.

## Kiến trúc hệ thống
Hệ thống được thiết kế đáp ứng đúng mô hình 3 thành phần (Servers) độc lập:

1. **Server Nhận & Gửi (Sender Server):** - Đảm nhận bởi `sender.py` và `tcp_example.py`.
   - Chức năng: Mở camera, đọc khung hình, nén ảnh, đóng gói thành định dạng JSON và liên tục stream dữ liệu qua giao thức TCP (Port 6100).
2. **Server Xử Lý (Processing Server):** - Đảm nhận bởi `receiver.py` (chạy PySpark) và `detect_object.py` (chạy MediaPipe).
   - Chức năng: Kết nối TCP đến Sender, hứng luồng dữ liệu bằng `socketTextStream`, áp dụng mô hình dữ liệu lớn qua **PySpark RDD (Micro-batch)**. Dữ liệu phân tán được giải mã và đẩy vào mô hình AI để tìm Bounding Box của đối tượng "Người".
3. **Server Lưu Trữ (Storage Server):** - Tích hợp tại bước cuối của tiến trình `receiver.py`.
   - Chức năng: Sau khi RDD xử lý xong mỗi khung hình, kết quả (bao gồm tọa độ, số lượng người, thời gian) được xuất tĩnh ra hệ thống file nội bộ dưới định dạng `.json` tại thư mục `json_output/`.

## Cấu trúc thư mục

```text
project_root/
│
├── models/
│   └── efficientdet_lite0.tflite   # File mô hình nhận diện của MediaPipe
├── json_output/                    # Thư mục lưu kết quả JSON tự động
├── detect_object.py                # Core xử lý AI (MediaPipe)
├── tcp_example.py                  # Cấu hình mạng và TCP Socket
├── sender.py                       # Server 1: Đọc Camera & Gửi TCP
├── receiver.py                     # Server 2 & 3: PySpark RDD & Lưu JSON
└── README.md                       # Tài liệu hướng dẫn
```

## Cài đặt thư viện và Tải Model

1. Cài đặt các gói thư viện cần thiết bằng lệnh:
   pip install pyspark mediapipe opencv-python numpy

2. Tải file mô hình nhận diện và đặt vào thư mục `models/`:
   Link tải: https://storage.googleapis.com/mediapipe-models/object_detector/efficientdet_lite0/float32/1/efficientdet_lite0.tflite

## Hướng dẫn chạy hệ thống

Mở 2 cửa sổ Terminal tại thư mục gốc của dự án và chạy lần lượt:

Bước 1: Khởi động Server gửi (Terminal 1)
   python sender.py

Bước 2: Khởi động Server xử lý PySpark (Terminal 2)
   python receiver.py

