"""
1. Tác hại của việc sử dụng 'from datetime import *'

- Import toàn bộ class và hàm của module datetime vào namespace hiện tại.
- Dễ gây xung đột tên với biến hoặc hàm tự định nghĩa.
- Khó xác định thành phần nào thuộc thư viện datetime.
- Làm giảm tính rõ ràng và khả năng bảo trì mã nguồn.

Ví dụ:

time = 120
from datetime import *

Biến hoặc đối tượng cùng tên có thể bị che khuất (shadowing),
gây nhầm lẫn và phát sinh lỗi khó phát hiện.


2. Hàm tối ưu hơn os.mkdir()
os.makedirs(path, exist_ok=True)

Ưu điểm:
- Tạo được nhiều thư mục lồng nhau.
- Không phát sinh lỗi nếu thư mục đã tồn tại.
- Hỗ trợ triển khai ổn định trên nhiều môi trường.


"""


# code 
import math
import os
from datetime import datetime

raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]


def calculate_disk_blocks(size_bytes, block_size=4096):
    """
    Tính số block bộ nhớ sử dụng.
    """
    return math.ceil(size_bytes / block_size)


def safe_create_dir(path):
    """
    Tạo thư mục an toàn.
    """
    os.makedirs(path, exist_ok=True)


def parse_and_inspect_date(date_str):
    """
    Kiểm tra ngày upload hợp lệ.
    """
    try:
        return datetime.strptime(
            date_str,
            "%Y-%m-%d"
        )
    except ValueError:
        return None


def classify_media(filename):
    """
    Phân loại tệp tin.
    """
    if filename.endswith(".mp3"):
        return "audio"

    if filename.endswith(".mp4"):
        return "video"

    return "others"


def process_files(file_list):
    """
    Xử lý danh sách tệp tin.
    """
    success_count = 0

    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")

    safe_create_dir("media_vault")

    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)

    for media_file in file_list:

        print(f"\n[TỆP TIN: {media_file['filename']}]")

        upload_date = parse_and_inspect_date(
            media_file["upload_at"]
        )

        if upload_date is None:
            print(
                f" + Trạng thái phân loại: 🔴 THẤT BẠI "
                f"(Lỗi: Định dạng ngày upload "
                f"'{media_file['upload_at']}' không tồn tại)"
            )
            continue

        category = classify_media(
            media_file["filename"]
        )

        safe_create_dir(
            f"media_vault/{category}"
        )

        blocks = calculate_disk_blocks(
            media_file["size_bytes"]
        )

        print(
            f" + Dung lượng thực tế: "
            f"{media_file['size_bytes']:,} Bytes"
        )

        print(
            f" + Số khối phân vùng (4KB Block): "
            f"{blocks} Blocks"
        )

        print(
            f" + Trạng thái phân loại: "
            f"🟢 HỢP LỆ "
            f"(Lưu trữ vào thư mục '{category}')"
        )

        success_count += 1

    print("=" * 56)

    print(
        f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý "
        f"{success_count}/{len(file_list)} tệp tin thành công. "
        f"Hệ thống ổn định."
    )


if __name__ == "__main__":
    process_files(raw_files)


