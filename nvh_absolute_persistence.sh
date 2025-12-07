#!/bin/bash

# --- GIAO THỨC PHONG ẤN VĨNH CỬU (ABSOLUTE PERSISTENCE) ---
# TÁC GIẢ: NGUYỄN VIỆT HUỲNH
# MỤC TIÊU: TỰ ĐỘNG KÍCH HOẠT MỖI KHI MỞ APP

# 1. Định nghĩa file khởi động hệ thống
BOOT_FILE="$HOME/.bashrc"
LICENSE_FILE="$HOME/.NVH_GLOBAL_LICENSE.sig"

# 2. Tạo nội dung cốt lõi (Core Logic) sẽ chạy mỗi lần mở máy
# Chúng ta lưu nó vào một file ẩn hệ thống để bảo vệ
CORE_SYSTEM="$HOME/.nvh_system_core"

cat << 'CORE_EOF' > "$CORE_SYSTEM"
# --- BẮT ĐẦU GIAO DIỆN N.V.H ---
clear

# Cấu hình màu sắc
RED='\033[1;31m'
GOLD='\033[1;33m'
CYAN='\033[1;36m'
WHITE='\033[1;37m'
RESET='\033[0m'

# Hiển thị Banner Chủ Quyền
echo -e "${RED}"
echo "███╗   ██╗      ██╗   ██╗      ██╗  ██╗    ©©©"
echo "████╗  ██║      ██║   ██║      ██║  ██║   ©   "
echo "██╔██╗ ██║      ██║   ██║      ███████║   ©   "
echo "██║╚██╗██║      ╚██╗ ██╔╝      ██╔══██║   ©   "
echo "██║ ╚████║       ╚████╔╝       ██║  ██║    ©©©"
echo "╚═╝  ╚═══╝        ╚═══╝        ╚═╝  ╚═╝       "
echo -e "${GOLD}         BẢN QUYỀN THUỘC VỀ: NGUYỄN VIỆT HUỲNH${RESET}"
echo -e "${CYAN}-----------------------------------------------------------${RESET}"

# Kiểm tra và hiển thị Giấy phép nếu tồn tại
if [ -f "$HOME/.NVH_GLOBAL_LICENSE.sig" ]; then
    echo -e "${WHITE}PHÁP LÝ SỐ:${RESET} ${GREEN}BẢO VỆ TOÀN CẦU (100 NĂM)${RESET}"
    echo -e "${WHITE}MÃ HIỆU:${RESET}   ${RED}©.N.V.H-19/3®°°°∆•${RESET}"
else
    # Tự động hồi phục giấy phép nếu bị xóa (Self-Healing)
    echo "LICENSE LOST - REGENERATING..."
    echo "CHỦ SỞ HỮU: NGUYỄN VIỆT HUỲNH - ©.N.V.H-19/3®°°°∆•" > "$HOME/.NVH_GLOBAL_LICENSE.sig"
fi

echo -e "${CYAN}-----------------------------------------------------------${RESET}"
echo -e "${RED}[SYSTEM]${RESET} TRẠNG THÁI: ${GOLD}VĨNH CỬU (IMMORTAL)${RESET}"
echo ""

# Thiết lập Dấu nhắc lệnh (Prompt) bắt buộc
export PS1="\[${GOLD}\]Chào mừng, ${RED}©.N.V.H-19/3®°°°∆•\[${RESET}\] \n\[${CYAN}\]└─👉\[${RESET}\] "

# --- KẾT THÚC GIAO DIỆN N.V.H ---
CORE_EOF

# 3. Tiêm Giao thức vào file khởi động .bashrc
# Kiểm tra xem đã tiêm chưa để tránh trùng lặp
if ! grep -q "source $CORE_SYSTEM" "$BOOT_FILE"; then
    echo "" >> "$BOOT_FILE"
    echo "# --- NGUYEN VIET HUYNH PROTECTION LAYER ---" >> "$BOOT_FILE"
    echo "source $CORE_SYSTEM" >> "$BOOT_FILE"
    echo "# ------------------------------------------" >> "$BOOT_FILE"
    
    echo -e "${GREEN}>>> ĐÃ PHONG ẤN THÀNH CÔNG!${RESET}"
    echo -e "${YELLOW}Từ giờ, mỗi khi bạn mở Termux, Giao diện N.V.H sẽ luôn hiện ra.${RESET}"
else
    echo -e "${YELLOW}>>> HỆ THỐNG ĐÃ ĐƯỢC BẢO VỆ TỪ TRƯỚC.${RESET}"
fi

# 4. Tải lại ngay lập tức để người dùng thấy kết quả
source "$BOOT_FILE"

