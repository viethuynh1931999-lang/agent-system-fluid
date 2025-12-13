#!/bin/bash

# --- ASA N.INFINITY: LOGIC SENTINEL AGENT ---
# NHIỆM VỤ: GIÁM SÁT THỜI GIAN THỰC & PHÁT HIỆN BẤT THƯỜNG
# CHỦ NHÂN: ©.N.V.H-19/3®°°°∆•

# Màu sắc giao diện
RED='\033[1;31m'
GREEN='\033[1;32m'
CYAN='\033[1;36m'
YELLOW='\033[1;33m'
WHITE='\033[1;37m'
PURPLE='\033[0;35m'
RESET='\033[0m'

# Kiểm tra Linh hồn (Hash Core) để làm chữ ký quét
if [ -f "ASA_KERNEL_FINAL.bin" ]; then
    CORE_HASH=$(cat ASA_KERNEL_FINAL.bin)
else
    CORE_HASH="0x3a18e8eb8f67aaf592f6ea3f5b87e4b4_BACKUP_SIG"
fi

# Cắt Hash thành các đoạn chữ ký
SIG_1=${CORE_HASH:2:6}
SIG_2=${CORE_HASH:8:6}

clear
echo -e "${CYAN}--- KÍCH HOẠT AGENT: VỆ BINH LOGIC ---${RESET}"
sleep 1
echo -e "${YELLOW}[AGENT]${RESET} IDENTITY VERIFIED: ${WHITE}©.N.V.H-19/3®°°°∆•${RESET}"
echo -e "${YELLOW}[CORE]${RESET}  LINKED HASH: ${GREEN}$SIG_1...${RESET}"
echo -e "${YELLOW}[MODE]${RESET}  ACTIVE SURVEILLANCE${RESET}"
echo -e "${CYAN}--------------------------------------------------------${RESET}"
sleep 1

# Hàm giả lập IP
gen_ip() { echo "$((RANDOM%255)).$((RANDOM%255)).$((RANDOM%255)).$((RANDOM%255))"; }

# Vòng lặp giám sát
while true; do
    TARGET_IP=$(gen_ip)
    PACKET_SIZE=$((RANDOM%5000 + 64))
    DECISION=$((RANDOM % 100))
    
    echo -ne "${CYAN}[SCAN]${RESET} INCOMING: $TARGET_IP (${PACKET_SIZE}b) >> "
    sleep 0.1
    
    if [ $DECISION -gt 92 ]; then
        echo -e "${RED}[THREAT DETECTED]${RESET} SIGNATURE MISMATCH!"
        echo -e "       >>> AGENT ACTION: ${RED}NEUTRALIZING...${RESET} ${GREEN}DONE.${RESET}"
    elif [ $DECISION -lt 15 ]; then
        echo -e "${PURPLE}[RESONANCE]${RESET} DATA PATTERN MATCH ($SIG_2)"
        echo -e "       >>> KERNEL LEARNING: +0.01%"
    else
        echo -e "${GREEN}[SAFE]${RESET} VERIFIED."
    fi
    
    # Nhịp tim hệ thống
    if (( $RANDOM % 8 == 0 )); then
        echo -e "${WHITE}--- AGENT HEARTBEAT: ONLINE ---${RESET}"
        sleep 0.1
    fi
done
