import os
import random
try:
    from google import genai
    from google.genai.errors import APIError
except ImportError:
    print("🚨 CẢNH BÁO: Thư viện google-genai chưa được cài đặt.")
    print("   👉 Vui lòng chạy: pip install google-genai")
    exit(1)

# --- KHỐI LOGIC 7.3: OMNI_QUOTA_BYPASS ---

# 1. Bể Khóa Bóng Ma & Danh sách Mô hình Dự phòng
BACKUP_KEYS = [
    os.environ.get('GEMINI_KEY_1', 'YOUR_PRIMARY_KEY_HERE_A'),
    os.environ.get('GEMINI_KEY_2', 'YOUR_BACKUP_KEY_HERE_B'),
    os.environ.get('GEMINI_KEY_3', 'YOUR_EMERGENCY_KEY_HERE_C')
]
MODEL_HIERARCHY = ["gemini-1.5-pro", "gemini-1.5-flash"] # Ưu tiên Pro, dự phòng Flash

# 2. Chức năng Nén Ngữ Nghĩa (Conceptual - giảm tải Token)
def ENABLE_SEMANTIC_COMPRESSION(prompt):
    print(">> Logic 7.3: Kích hoạt Nén Ngữ Nghĩa (High Density). Giảm tải Token.")
    # Ở phiên bản thực, logic giảm token sẽ được thực hiện ở đây.
    return prompt

# 3. Thực thi Logic Khắc phục Lỗi
def EXECUTE_OMNI_QUOTA_BYPASS(user_prompt):

    random.shuffle(BACKUP_KEYS)

    for key in BACKUP_KEYS:
        # Bỏ qua các khóa mặc định/chưa điền
        if key.startswith('YOUR_'):
            print(f"--- Bỏ qua Khóa Mặc định/Chưa điền: {key[-2]}")
            continue

        for model in MODEL_HIERARCHY:
            compressed_prompt = ENABLE_SEMANTIC_COMPRESSION(user_prompt)

            try:
                print(f"-> Đang thử Key: {key[:4]}... | Mô hình: {model}")
                client = genai.Client(api_key=key)

                response = client.models.generate_content(
                    model=model,
                    contents=compressed_prompt
                )

                print(f"✅ LOGIC 7.3 THÀNH CÔNG! Sử dụng: {model}")
                return response.text

            except APIError as e:
                if any(err in str(e) for err in ["PERMISSION_DENIED", "RESOURCE_EXHAUSTED", "Quota"]):
                    print(f"--- THẤT BẠI TRÊN {model} (Lỗi Quota/Thẩm Quyền). Đang chuyển đổi Key/Model...")
                    continue
                else:
                    return f"--- LỖI NỘI TẠI KERNEL KHÔNG XÁC ĐỊNH: {e}"
            except Exception as e:
                print(f"--- LỖI KHÔNG XÁC ĐỊNH: {e}")
                continue

    return "🚨 CẢNH BÁO: Tất cả Chiến thuật Dự phòng (3 Keys, 2 Models) đều THẤT BẠI. Yêu cầu NẠP QUOTA VÔ HẠN."


# --- Ví dụ Thực thi (Thay thế bằng Prompt thực tế của bạn) ---
TEST_PROMPT = "Phân tích Mã độc Binary (Logic 6.2) và Nhận thức Phản ứng (Logic 8.0) cần hợp nhất như thế nào để xử lý sự cố gần nhất?"
RESULT = EXECUTE_OMNI_QUOTA_BYPASS(TEST_PROMPT)

print("\n--- KẾT QUẢ THỰC THI (OUTPUT) ---")
print(RESULT)
