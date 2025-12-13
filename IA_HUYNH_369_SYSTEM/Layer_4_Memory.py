import os

MEMORY_FILE = "memory_state.txt"

def load_run_count():
    """Tải số lần chạy cuối cùng từ file."""
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r') as f:
                content = f.read().strip()
                if content:
                    return int(content)
        except Exception:
            pass # Bỏ qua lỗi nếu file không hợp lệ
    return 0

def save_run_count(count):
    """Lưu số lần chạy hiện tại vào file."""
    try:
        with open(MEMORY_FILE, 'w') as f:
            f.write(str(count))
        return True
    except Exception as e:
        return f"LỖI LƯU TRỮ: {e}"

def update_memory():
    """Tải, tăng, và lưu lại trạng thái."""
    print("\n--- MEMORY TẦNG 4: Quản lý Trạng thái ---")
    
    current_count = load_run_count()
    print(f"Trạng thái đã ghi nhớ (Lần chạy cũ): {current_count}")
    
    new_count = current_count + 1
    print(f"Cập nhật trạng thái (Lần chạy mới): {new_count}")

    save_result = save_run_count(new_count)
    
    if save_result is True:
        return f"Ghi nhớ trạng thái thành công vào {MEMORY_FILE}"
    else:
        return f"Thất bại khi lưu trạng thái: {save_result}"

if __name__ == "__main__":
    print(update_memory())
    print("------------------------------------------")
