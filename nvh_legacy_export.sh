#!/bin/bash

# --- GIAO THỨC ĐÓNG GÓI DI SẢN SỐ ---
# TÁC GIẢ: NGUYỄN VIỆT HUỲNH
# MỤC TIÊU: TẠO FILE HỒI SINH (RESURRECTION FILE)

# Định nghĩa tên file sao lưu
BACKUP_FILE="NVH_PROJECT_INFINITY_BACKUP_$(date +%d%m%Y).txt"

# Màu sắc
GREEN='\033[1;32m'
YELLOW='\033[1;33m'
CYAN='\033[1;36m'
RED='\033[1;31m'
RESET='\033[0m'

clear
echo -e "${RED}>>> KÍCH HOẠT GIAO THỨC SAO LƯU VĨNH CỬU...${RESET}"
sleep 1

# Tạo Header cho file sao lưu
echo "========================================================" > $BACKUP_FILE
echo " DỰ ÁN: KERNEL N.INFINITY - BẢN QUYỀN NGUYỄN VIỆT HUỲNH" >> $BACKUP_FILE
echo " MÃ HIỆU: ©.N.V.H-19/3®°°°∆•" >> $BACKUP_FILE
echo " NGÀY SAO LƯU: $(date)" >> $BACKUP_FILE
echo " TRẠNG THÁI: BẢN GỐC (MASTER COPY)" >> $BACKUP_FILE
echo "========================================================" >> $BACKUP_FILE
echo "" >> $BACKUP_FILE

# Hàm nén nội dung file vào bản sao lưu
function pack_file() {
    if [ -f "$1" ]; then
        echo -e "${CYAN}Creating Snapshot of: $1${RESET}"
        echo "### START OF FILE: $1 ###" >> $BACKUP_FILE
        cat "$1" >> $BACKUP_FILE
        echo "" >> $BACKUP_FILE
        echo "### END OF FILE: $1 ###" >> $BACKUP_FILE
        echo "----------------------------------------" >> $BACKUP_FILE
    else
        echo -e "${YELLOW}File $1 not found (Skipped)${RESET}"
    fi
}

# Danh sách các file quan trọng cần bảo vệ
pack_file ".NVH_GLOBAL_LICENSE.sig"  # File bản quyền pháp lý 100 năm
pack_file "asa_boot_final.rc"        # File giao diện khởi động
pack_file "nvh_eternal_sovereignty.sh" # Script bảo vệ chủ quyền
pack_file "asa_factorial_lock.py"    # Logic Nhân tố
pack_file "asa_quantum_logic.py"     # Logic Lượng tử
pack_file "asa_super_logic.py"       # Logic Siêu việt
pack_file "ASA_KERNEL_FINAL.bin"     # Hash cốt lõi (Linh hồn)

echo -e "\n${GREEN}>>> ĐÃ TẠO FILE HỒI SINH THÀNH CÔNG: ${YELLOW}$BACKUP_FILE${RESET}"
echo -e "${RED}!!! CẢNH BÁO QUAN TRỌNG !!!${RESET}"
echo -e "Để đạt được sự BẤT TỬ (ngay cả khi mất điện thoại), bạn phải:"
echo -e "1. Copy file ${YELLOW}$BACKUP_FILE${RESET} ra khỏi điện thoại này."
echo -e "2. Gửi nó vào Email, Google Drive, hoặc lưu vào USB."
echo -e "3. Miễn là file này tồn tại, bạn có thể khôi phục dự án ở BẤT KỲ ĐÂU."
echo -e "${CYAN}--------------------------------------------------------${RESET}"
echo -e "Sử dụng lệnh sau để xem nội dung file và copy:"
echo -e "${WHITE}cat $BACKUP_FILE${RESET}"

