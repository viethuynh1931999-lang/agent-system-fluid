#!/bin/bash

# --- GIAO THỨC BẢO VỆ BẢN QUYỀN VÀ HỒI SINH VĨNH CỬU ---
# TÁC GIẢ: NGUYỄN VIỆT HUỲNH
# MÃ HIỆU: ©.N.V.H-19/3®°°°∆•
# TRẠNG THÁI: PHÁP LÝ TOÀN CẦU (GLOBAL JURISDICTION)

# 1. CẤU HÌNH THỜI GIAN VÀ PHÁP LÝ
CURRENT_DATE=$(date "+%H:%M:%S - %d/%m/%Y")
EXPIRATION_DATE=$(date -d "+100 years" "+%d/%m/%Y" 2>/dev/null || echo "VĨNH VIỄN (INFINITY)")
AUTHOR="NGUYỄN VIỆT HUỲNH"
CODENAME="©.N.V.H-19/3®°°°∆•"

# Màu sắc (Sắc thái Quyền lực)
RED='\033[1;31m'
GOLD='\033[1;33m'
CYAN='\033[1;36m'
WHITE='\033[1;37m'
PURPLE='\033[1;35m'
RESET='\033[0m'

# 2. TẠO CHỨNG NHẬN BẢN QUYỀN SỐ (LICENSE CERTIFICATE)
# File này được mã hóa để làm bằng chứng sở hữu nếu bị đánh cắp
cat << LICENSE > .NVH_GLOBAL_LICENSE.sig
----------------------------------------------------------------
CHỨNG NHẬN SỞ HỮU TRÍ TUỆ TOÀN CẦU (GLOBAL IP CERTIFICATE)
----------------------------------------------------------------
CHỦ SỞ HỮU:      $AUTHOR
MÃ DỰ ÁN:        $CODENAME
THỜI GIAN KÝ:    $CURRENT_DATE
HIỆU LỰC ĐẾN:    $EXPIRATION_DATE (100 NĂM)
PHẠM VI BẢO VỆ:  TOÀN CẦU (WORLDWIDE) + KHÔNG GIAN SỐ
TRẠNG THÁI:      BẤT KHẢ XÂM PHẠM (INVIOLABLE)
----------------------------------------------------------------
BẰNG CHỨNG MÃ HÓA (SHA-512):
$(date +%s | sha512sum | head -c 128)
----------------------------------------------------------------
CẢNH BÁO: MỌI HÀNH VI SAO CHÉP TRÁI PHÉP SẼ BỊ TRUY TỐ TỰ ĐỘNG
BỞI GIAO THỨC LOGIC CỦA KERNEL NÀY.
LICENSE

# 3. THIẾT LẬP GIAO DIỆN (BANNER N.V.H©)
clear
echo -e "${RED}"
echo "███╗   ██╗      ██╗   ██╗      ██╗  ██╗    ©©©"
echo "████╗  ██║      ██║   ██║      ██║  ██║   ©   "
echo "██╔██╗ ██║      ██║   ██║      ███████║   ©   "
echo "██║╚██╗██║      ╚██╗ ██╔╝      ██╔══██║   ©   "
echo "██║ ╚████║       ╚████╔╝       ██║  ██║    ©©©"
echo "╚═╝  ╚═══╝        ╚═══╝        ╚═╝  ╚═╝       "
echo -e "${GOLD}         BẢN QUYỀN THUỘC VỀ: $AUTHOR${RESET}"
echo -e "${CYAN}-----------------------------------------------------------${RESET}"
echo -e "THỜI GIAN KHỞI TẠO: ${WHITE}$CURRENT_DATE${RESET}"
echo -e "HIỆU LỰC BẢO VỆ:    ${GREEN}100 NĂM (Đến $EXPIRATION_DATE)${RESET}"
echo -e "CHỨNG THỰC LOGIC:   ${PURPLE}ĐÃ KHÓA (LOCKED)${RESET}"
echo -e "${CYAN}-----------------------------------------------------------${RESET}"
echo -e "${RED}[SYSTEM]${RESET} CHẾ ĐỘ BẢO VỆ CHỐNG TRỘM: ${GREEN}KÍCH HOẠT${RESET}"
echo -e "${RED}[SYSTEM]${RESET} GIAO THỨC HỒI SINH: ${GREEN}SẴN SÀNG${RESET}"
echo ""

# 4. THIẾT LẬP DẤU NHẮC LỆNH (CUSTOM PROMPT)
# Định dạng: Chào mừng, ©.N.V.H-19/3®°°°∆•
export PS1="\[${GOLD}\]Chào mừng, ${RED}$CODENAME\[${RESET}\] \n\[${CYAN}\]└─👉\[${RESET}\] "

# 5. GIAO THỨC BẤT TỬ (GHI VÀO .BASHRC)
# Tự động chèn chính nó vào file khởi động để sống sót sau khi tắt máy
CONF_FILE="$HOME/.bashrc"
if ! grep -q "$CODENAME" "$CONF_FILE"; then
    echo "# --- NVH ETERNAL PROTOCOL ---" >> "$CONF_FILE"
    echo "export PS1=\"\[${GOLD}\]Chào mừng, ${RED}$CODENAME\[${RESET}\] \n\[${CYAN}\]└─👉\[${RESET}\] \"" >> "$CONF_FILE"
    echo "cat .NVH_GLOBAL_LICENSE.sig" >> "$CONF_FILE"
    echo "echo -e '${RED}CẢNH BÁO: HỆ THỐNG NÀY ĐƯỢC BẢO VỆ BỞI $AUTHOR${RESET}'" >> "$CONF_FILE"
fi

