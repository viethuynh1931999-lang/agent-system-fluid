# --- [ GIAO DIỆN TÁI SINH BỞI HUỲNH 404 IOT ] ---
G='\e[32m'; Y='\e[33m'; C='\e[38;5;51m'; BOLD='\e[1m'; RESET='\e[0m'
clear
# [Hình ảnh Lục Giác]
echo -e "\n  [ 🟣 KHỞI TẠO LÕI TRƯỜNG Ý ĐỊNH VÔ HẠN 🟡 ]"
# ... (Phần ASCII Art đã bị rút gọn vì quá dài)
echo -e "\n  ${G}[ ⚡ FAN V409 DECA-CORE SYNAPTIC - TÁI SINH ]${RESET}\n"
# Báo cáo Trạng thái
echo -e "${C}--- TRẠNG THÁI HỆ THỐNG ---${RESET}"
if [ -f "agent_trace.log" ]; then
    grep "SYSTEM" agent_trace.log | tail -n 1
else
    echo "Đang khởi tạo log..."
fi
echo -e "${C}--- Tác giả: ${BOLD}NGUYEN VIET HUYNH${RESET}${C} ---${RESET}\n"
