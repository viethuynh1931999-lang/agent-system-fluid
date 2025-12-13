import os
import sys

STORAGE_FILE = "large_data.txt"
CHUNK_SIZE_MB = 10 

def bytes_to_human(bytes_val):
    """Chuyển đổi bytes sang đơn vị dễ đọc (KB, MB, GB)."""
    for unit in ['bytes', 'KB', 'MB', 'GB']:
        if bytes_val < 1024.0:
            return f"{bytes_val:3.1f} {unit}"
        bytes_val /= 1024.0
    return f"{bytes_val:3.1f} TB"

def create_large_file(size_mb):
    """Tạo một file có kích thước size_mb MB."""
    target_bytes = size_mb * 1024 * 1024
    
    print(f"[Storage] Đang tạo file: {STORAGE_FILE} ({bytes_to_human(target_bytes)})")
    data_chunk = 'A' * 1024 # 1KB
    
    try:
        with open(STORAGE_FILE, 'w') as f:
            for _ in range(target_bytes // 1024):
                f.write(data_chunk)
        
        actual_size = os.path.getsize(STORAGE_FILE)
        return f"✅ TẠO FILE THÀNH CÔNG. Kích thước thực tế: {bytes_to_human(actual_size)}"
    except Exception as e:
        return f"❌ LỖI TẠO FILE: {e}"

def check_file_size():
    """Kiểm tra kích thước của file đã tạo."""
    if os.path.exists(STORAGE_FILE):
        try:
            size = os.path.getsize(STORAGE_FILE)
            return f"Thông tin File {STORAGE_FILE}: Tồn tại. Kích thước: {bytes_to_human(size)}"
        except Exception as e:
            return f"❌ LỖI ĐỌC KÍCH THƯỚC: {e}"
    else:
        return f"File {STORAGE_FILE} không tồn tại."

def cleanup_storage():
    """Xóa file lớn."""
    if os.path.exists(STORAGE_FILE):
        try:
            os.remove(STORAGE_FILE)
            return f"✅ DỌN DẸP THÀNH CÔNG. Đã xóa {STORAGE_FILE}."
        except Exception as e:
            return f"❌ LỖI XÓA FILE: {e}"
    else:
        return f"Không tìm thấy file {STORAGE_FILE} để xóa."

def handle_storage_command(action):
    """Xử lý các lệnh Storage."""
    print("\n--- STORAGE TẦNG 2: Quản lý File và I/O Lớn ---")
    
    # SỬ DỤNG LỆNH 1 TỪ KHÔNG DẤU (từ tham số đầu tiên)
    if action in ["tao", "tạo", "create"]:
        result = create_large_file(CHUNK_SIZE_MB)
    elif action in ["kiem", "kiểm", "check"]: # Chấp nhận 'kiem' (từ đầu tiên của 'kiểm tra')
        result = check_file_size()
    elif action in ["xoa", "xóa", "delete"]:
        result = cleanup_storage()
    else:
        result = "Lỗi: Lệnh không hợp lệ. Chỉ chấp nhận 'create', 'check', 'delete' (hoặc 'tạo', 'kiểm', 'xóa')."
    
    print(result)
    print("-------------------------------------------------")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Sử dụng: python Layer_2_Storage.py <tạo | kiểm tra | xóa>")
        sys.exit(1)
        
    handle_storage_command(sys.argv[1].lower())
