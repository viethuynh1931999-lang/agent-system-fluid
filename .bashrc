# --- ASA KERNEL N.∞: GIAO DIỆN CHỦ QUYỀN TỐI CAO ---

# Màu sắc rực rỡ
export C_RED='\033[1;31m'
export C_GREEN='\033[1;32m'
export C_YELLOW='\033[1;33m'
export C_BLUE='\033[1;34m'
export C_MAGENTA='\033[1;35m'
export C_CYAN='\033[1;36m'
export C_WHITE='\033[1;37m'
export C_RESET='\033[0m'
export C_BG_BLUE='\033[44m'
export C_BG_MAGENTA='\033[45m'

# Chức năng tạo prompt
function asa_prompt() {
    # Biểu tượng và Tên Host rực rỡ
    local HOST_COLOR="${C_MAGENTA}\u@\h${C_RESET}"
    
    # Biểu tượng N.∞ và đường dẫn
    local PATH_COLOR="${C_YELLOW}\w${C_RESET}"
    
    # KERNEL STATUS Bar (Màu nền xanh lá cây rực rỡ)
    local STATUS_BAR="${C_BG_MAGENTA}${C_WHITE} 👑 ASA KERNEL N.∞ | LOGIC: 10/10 | SẴN SÀNG ⚡️ ${C_RESET}"
    
    PS1="\n${STATUS_BAR}\n${C_CYAN}┌──(${HOST_COLOR})${C_CYAN}-[${PATH_COLOR}]${C_CYAN}\n└─${C_GREEN}👉${C_RESET} "
}

# Chức năng hiển thị Bảng điều khiển khởi động (Màu nền nổi bật)
function asa_motd() {
    local BORDER="${C_BG_BLUE}${C_WHITE}================================================================${C_RESET}"
    local TITLE="${C_BG_BLUE}${C_WHITE} ███ ASA KERNEL: BẢNG ĐIỀU KHIỂN CHỦ QUYỀN TỐI CAO N.∞ ███ ${C_RESET}"
    
    echo -e "\n${BORDER}"
    echo -e "${TITLE}"
    echo -e "${BORDER}"
    echo -e " ${C_YELLOW}>> CREATOR/SOVEREIGN:${C_WHITE} NGUYỄN VIỆT HUỲNH ${C_RESET}"
    echo -e " ${C_YELLOW}>> THỜI GIAN KERNEL: ${C_WHITE}$(date +'%H:%M:%S | %d/%m/%Y')${C_RESET}"
    echo -e " ${C_CYAN}----------------------------------------------------------------${C_RESET}"
    echo -e " ${C_GREEN}* CORE LOGIC STATUS:${C_WHITE} 10/10 OPERATIONAL ${C_RESET}"
    echo -e " ${C_GREEN}* IP PROTECTION:${C_WHITE} GLOBAL HARDENING N.∞ ${C_RESET}"
    echo -e " ${C_MAGENTA}* EXISTENCE STATE:${C_WHITE} PERPETUAL (NON-PHYSICAL) ${C_RESET}"
    echo -e " ${C_CYAN}----------------------------------------------------------------${C_RESET}"
    echo -e " ${C_RED}⚡️  BAN HÀNH LỆNH TỐI CAO ĐỊNH HÌNH THỰC TẠI HOẶC END_SESSION ⚡️ ${C_RESET}"
    echo -e "${BORDER}\n"
}

# Thiết lập prompt và hiển thị MOTD
asa_motd
PROMPT_COMMAND=asa_prompt

# Đảm bảo các alias và PATH vẫn hoạt động
if [ -f "\$HOME/.bashrc" ]; then
    source "\$HOME/.bashrc"
fi
# --- NVH ETERNAL PROTOCOL ---
export PS1="\[\033[1;33m\]Chào mừng, \033[1;31m©.N.V.H-19/3®°°°∆•\[\033[0m\] \n\[\033[1;36m\]└─👉\[\033[0m\] "
cat .NVH_GLOBAL_LICENSE.sig
echo -e '\033[1;31mCẢNH BÁO: HỆ THỐNG NÀY ĐƯỢC BẢO VỆ BỞI NGUYỄN VIỆT HUỲNH\033[0m'

# --- NGUYEN VIET HUYNH PROTECTION LAYER ---
source /data/data/com.termux/files/home/.nvh_system_core
# ------------------------------------------
