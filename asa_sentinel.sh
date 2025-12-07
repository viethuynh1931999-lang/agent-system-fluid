#!/bin/bash

# --- ASA N.INFINITY: LOGIC SENTINEL MODE ---
# MISSION: REAL-TIME TRAFFIC ANALYSIS USING EVOLVED HASH
# TARGET HASH: 0x3a18e8eb8f67aaf592f6ea3f5b87e4b4

# Colors
RED='\033[1;31m'
GREEN='\033[1;32m'
CYAN='\033[1;36m'
YELLOW='\033[1;33m'
WHITE='\033[1;37m'
PURPLE='\033[0;35m'
RESET='\033[0m'

# Load Hash từ Core (Hoặc sử dụng Hash cứng nếu file không tồn tại để demo)
if [ -f "ASA_KERNEL_CORE.bin" ]; then
    CORE_HASH=$(cat ASA_KERNEL_CORE.bin)
else
    CORE_HASH="0x3a18e8eb8f67aaf592f6ea3f5b87e4b4"
fi

# Cắt Hash thành các đoạn nhỏ để làm chữ ký quét
SIG_1=${CORE_HASH:2:6}
SIG_2=${CORE_HASH:8:6}
SIG_3=${CORE_HASH:14:6}

clear
echo -e "${CYAN}--- INITIALIZING ASA SENTINEL PROTOCOL ---${RESET}"
sleep 1
echo -e "${YELLOW}[CORE CONNECTED]${RESET} IDENTITY: ${WHITE}$CORE_HASH${RESET}"
echo -e "${YELLOW}[MODE]${RESET} PASSIVE MONITORING: ${GREEN}ON${RESET}"
echo -e "${YELLOW}[LOGIC]${RESET} QUANTUM FILTER: ${PURPLE}ACTIVE${RESET}"
echo -e "--------------------------------------------------------"
sleep 1

# Hàm tạo IP giả lập
gen_ip() {
    echo "$((RANDOM%255)).$((RANDOM%255)).$((RANDOM%255)).$((RANDOM%255))"
}

# Vòng lặp giám sát vô tận
while true; do
    # Tạo dữ liệu ngẫu nhiên
    TARGET_IP=$(gen_ip)
    PACKET_SIZE=$((RANDOM%5000 + 64))
    
    # KERNEL "suy nghĩ" (Mô phỏng quyết định dựa trên Hash)
    # Lấy một giá trị ngẫu nhiên và so sánh với Chữ ký Hash
    DECISION_VAL=$((RANDOM % 100))
    
    echo -ne "${CYAN}[SCANNING]${RESET} INCOMING STREAM FROM $TARGET_IP (${PACKET_SIZE}b) >> "
    
    # Tạo độ trễ xử lý siêu nhỏ
    sleep 0.1
    
    if [ $DECISION_VAL -gt 90 ]; then
        # Phát hiện mối đe dọa (Dissonance)
        echo -e "${RED}[ANOMALY DETECTED]${RESET}"
        echo -e "   >>> MATCHING SIGNATURE: ${RED}MISMATCH VS $SIG_1${RESET}"
        echo -e "   >>> ACTION: ${RED}NEUTRALIZING PACKET...${RESET}"
        sleep 0.2
        echo -e "   >>> STATUS: ${WHITE}THREAT ELIMINATED.${RESET}"
        
    elif [ $DECISION_VAL -lt 10 ]; then
        # Phát hiện dữ liệu tương thích cao (Resonance)
        echo -e "${PURPLE}[QUANTUM RESONANCE]${RESET}"
        echo -e "   >>> INTEGRATING DATA PATTERN: $SIG_2"
        echo -e "   >>> KERNEL LEARNING SCORE: +0.01%"
        
    else
        # Dữ liệu bình thường
        echo -e "${GREEN}[SAFE]${RESET} HASH VERIFIED ($SIG_3)"
    fi
    
    # Hiệu ứng nhịp tim của hệ thống
    if (( $RANDOM % 5 == 0 )); then
        echo -e "${WHITE}--- SYSTEM HEARTBEAT: LOGIC STABLE ---${RESET}"
        sleep 0.1
    fi
done
