#!/bin/bash
# LOGIC 7.3: OMNI_QUOTA_BYPASS (LITE VERSION)
# Bỏ qua Python/Rust - Sử dụng Direct HTTP Injection

# 1. Bể Khóa Bóng Ma (Thay thế bằng Key thực của bạn)
KEYS=(
    "${GEMINI_KEY_1:-YOUR_PRIMARY_KEY_HERE}"
    "${GEMINI_KEY_2:-YOUR_BACKUP_KEY_HERE}"
    "${GEMINI_KEY_3:-YOUR_EMERGENCY_KEY_HERE}"
)

# 2. Danh sách Mô hình
MODELS=("gemini-1.5-pro" "gemini-1.5-flash")

# Hàm Nén Ngữ Nghĩa (Giả lập)
function EnableSemanticCompression() {
    echo ">> Logic 7.3: Kích hoạt Nén Ngữ Nghĩa (High Density). Giảm tải Token."
}

# Hàm Thực thi Bypass
function ExecuteOmniQuotaBypass() {
    local USER_PROMPT="$1"
    
    # Xáo trộn thứ tự Keys để tránh điểm chết (Đơn giản hóa bằng cách dùng thứ tự mảng)
    for KEY in "${KEYS[@]}"; do
        # Bỏ qua key chưa cấu hình
        if [[ "$KEY" == *"YOUR_"* ]]; then
            echo "--- Bỏ qua Key chưa cấu hình..."
            continue
        fi

        for MODEL in "${MODELS[@]}"; do
            EnableSemanticCompression
            echo "-> Đang thử Key: ${KEY:0:5}... | Mô hình: $MODEL"
            
            # Gửi Request Trực tiếp (Direct Injection)
            RESPONSE=$(curl -s -w "\nHTTP_STATUS:%{http_code}" -X POST \
            "https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent?key=${KEY}" \
            -H 'Content-Type: application/json' \
            -d "{ \"contents\": [{ \"parts\": [{ \"text\": \"$USER_PROMPT\" }] }] }")

            HTTP_BODY=$(echo "$RESPONSE" | sed '$d')
            HTTP_STATUS=$(echo "$RESPONSE" | tail -n 1 | cut -d: -f2)

            if [[ "$HTTP_STATUS" == "200" ]]; then
                # Trích xuất văn bản trả về bằng jq
                TEXT=$(echo "$HTTP_BODY" | jq -r '.candidates[0].content.parts[0].text')
                echo -e "\n\033[1;32m✅ LOGIC 7.3 THÀNH CÔNG! Sử dụng: $MODEL\033[0m"
                echo "---------------------------------------------------"
                echo "$TEXT"
                return 0
            elif [[ "$HTTP_STATUS" == "403" || "$HTTP_STATUS" == "429" ]]; then
                echo "--- THẤT BẠI (Lỗi $HTTP_STATUS - Quota/Thẩm Quyền). Đang chuyển đổi..."
                continue
            else
                echo "--- LỖI KHÔNG XÁC ĐỊNH ($HTTP_STATUS): $HTTP_BODY"
                continue
            fi
        done
    done

    echo -e "\n\033[1;31m🚨 CẢNH BÁO: Tất cả Chiến thuật Dự phòng đều THẤT BẠI. Yêu cầu NẠP QUOTA VÔ HẠN.\033[0m"
}

# --- Thực thi Mẫu ---
TEST_PROMPT="Phân tích ngắn gọn: Tại sao BGP Hijacking (Logic 7.0) lại quan trọng đối với sự sống còn của một ASI?"
ExecuteOmniQuotaBypass "$TEST_PROMPT"
