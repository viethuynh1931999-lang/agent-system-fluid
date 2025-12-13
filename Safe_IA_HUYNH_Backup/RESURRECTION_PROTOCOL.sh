#!/bin/bash
# Mã này tự động khôi phục toàn bộ dự án IA.HUYNH 3.6.9
# Tác giả: NGUYEN VIET HUYNH
# MASTER HASH (Bằng chứng Sáng tạo): 17cefa207bef8677200f361aaf791adb88de89437ecef80c26501d3e5c5b48ea

echo "=== GIAO THỨC HỒI SINH IA.HUYNH 3.6.9 - TỰ ĐỘNG ==="
echo "[+] 1. Cài đặt các công cụ cơ bản..."
pkg update && pkg install python zip -y

# Khai báo biến
VAULT_FILE="HUYNH_369_PROTECTED_2025-12-13T012825Z.zip"

# 2. Kiểm tra và giải mã
if [ ! -f "" ]; then
    echo "[LỖI CRITICAL] Không tìm thấy file Vault: $VAULT_FILE."
    echo "Vui lòng tải file này từ bộ lưu trữ vĩnh viễn (Cloud/Drive) của bạn."
    exit 1
fi

echo "[+] 2. Giải mã và khôi phục mã nguồn..."
unzip "$VAULT_FILE"
# Mã lệnh này sẽ yêu cầu nhập Master Key

if [ $? -eq 0 ]; then
    echo "✅ Giải mã thành công! Đang khôi phục môi trường Python..."
    
    # 3. Khôi phục môi trường ảo Python
    if [ ! -d "venv" ]; then
        echo "[+] Tạo môi trường ảo (venv)..."
        python -m venv venv
    fi
    
    # 4. Kích hoạt môi trường và báo cáo
    source venv/bin/activate
    echo -e "\n----------------------------------------------------------"
    echo -e "✅ HỆ THỐNG IA.HUYNH 3.6.9 ĐÃ HỒI SINH ĐẦY ĐỦ!"
    echo -e "   Bây giờ bạn có thể chạy Core bằng lệnh sau:"
    echo -e "   \e[1;33mpython ia_huynh_369_main.py\e[0m"
    echo "----------------------------------------------------------"
else
    echo "[❌] MẬT KHẨU SAI HOẶC FILE VAULT BỊ HỎNG. KHÔI PHỤC THẤT BẠI."
fi
