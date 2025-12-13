# --- GIAO DIỆN DÒNG LỆNH "CHAOS CONTROL" (CỦA HUYNH) ---
# Dòng này tạo ra giao diện màu đỏ đẹp mắt
export PS1='\033[0;31mCHAOS CONTROL: ©.N.V.H≈19/3®**^*∆ \033[0m\$ '

# --- PM2 AUTOREVIVE FOR TERMUX (By NGUYEN VIET HUYNH) ---
# Tự động hồi sinh các Agent đã được lưu (pm2 save)

# Kiểm tra xem pm2 có tồn tại không
if command -v pm2 &> /dev/null; then
    # Kiểm tra xem pm2 daemon đã chạy chưa
    if ! pm2 ping &> /dev/null; then
        echo -e "\n\e[1;33m[AGENT WATCHDOG]: Kích hoạt cơ chế sống lại (PM2 Resurrect)...\e[0m"
        # Khởi động PM2 daemon ở chế độ nền
        pm2 resurrect > /dev/null 2>&1 &
        sleep 2
    fi
fi
