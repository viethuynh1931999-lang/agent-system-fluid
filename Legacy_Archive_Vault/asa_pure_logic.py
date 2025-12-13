#!/usr/bin/env python3
import sys
import os
def main():
    """
    Hàm chính của script Python.
    In ra một thông báo chào mừng, phiên bản Python và các đối số dòng lệnh.
    """
    print("Chào mừng đến với ASA PURE LOGIC!")
    print(f"Phiên bản Python: {sys.version.split(' ')[0]}")
    print(f"Đường dẫn script: {os.path.abspath(__file__)}")

    # Xử lý đối số dòng lệnh một cách an toàn
    if len(sys.argv) > 1:
        print("\nCác đối số được cung cấp:")
        # Lặp qua các đối số, bỏ qua tên script ở sys.argv[0]
        for i, arg in enumerate(sys.argv[1:]):
            print(f"  Đối số {i+1}: '{arg}'")
    else:
        print("\nKhông có đối số nào được cung cấp.")

    # Quản lý và kiểm tra biến môi trường
    # Sử dụng os.getenv() với giá trị mặc định để tránh lỗi KeyError
    user_name = os.getenv("USER", "người dùng không xác định")
    term = os.getenv("TERM", "terminal không xác định")
    print(f"\nBiến môi trường USER: {user_name}")
    print(f"Biến môi trường TERM: {term}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Xử lý khi người dùng nhấn Ctrl+C
        print("\nHoạt động bị hủy bởi người dùng.")
        sys.exit(1)
    except Exception as e:
        # Xử lý các lỗi ngoại lệ khác
        print(f"\nĐã xảy ra lỗi không mong muốn: {e}")
        sys.exit(1)
