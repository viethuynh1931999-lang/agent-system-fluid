import decimal
# --- 🛠️ FIX DUNG LƯỢNG TERMUX VÀ LỖI BUILD ---

# 1. Tắt tiến trình bị treo (nếu còn)
pkill python

echo - e "\n\\e[1;31m[!] KHẨN CẤP: Đang dọn dẹp dung lượng Termux...\\e[0m"

# 2. XÓA CÁC GÓI VÀ DEPENDENCY KHÔNG DÙNG NỮA (Termux System Cleanup)
apt autoremove - y

# 3. XÓA BỘ NHỚ CACHE CỦA PIP (Đây là nơi các file build bị lỗi và tạm thời chiếm dung lượng)
# Điều này sẽ giải phóng hàng trăm MB đã bị chiếm bởi quá trình cài đặt
# numpy lỗi
rm - rf ~/.cache/pip

echo - e "✅ Đã dọn dẹp thành công. Tiến hành cài đặt lại công cụ hệ thống và Streamlit."

echo - e "\n\\e[1;36m[+] BƯỚC 4: Cài đặt lại Công cụ Xây dựng Hệ thống (Build Tools)...\\e[0m"
# Đảm bảo có đủ công cụ để biên dịch NumPy
pkg install clang make pkg-config - y

echo - e "\n\\e[1;36m[+] BƯỚC 5: Cài đặt lại Streamlit (Lần này sẽ thành công)...\\e[0m"
# Cài đặt lại sau khi đã dọn dẹp không gian
pip install - -upgrade streamlit redis requests

echo - e "\n\\e[1;36m[+] BƯỚC 6: KHỞI ĐỘNG LẠI DASHBOARD TRONG FOREGROUND...\\e[0m"
# Chạy lại Dashboard trong màn hình chính để kiểm tra log và Network URL chính xác
# KHÔNG DÙNG NOHUP & &
python - m streamlit run dashboard_faos.py - -server.address 0.0.0.0 - -server.port 8501
