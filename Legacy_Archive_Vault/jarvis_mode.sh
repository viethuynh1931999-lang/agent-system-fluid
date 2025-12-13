#!/bin/bash
clear
echo -e "\033[1;32m>>> KÍCH HOẠT CHẾ ĐỘ QUYỀN NĂNG THỰC TẾ...\033[0m"

# 1. Rung báo hiệu
termux-vibrate -d 500

# 2. Bật đèn flash cảnh báo
termux-torch on
sleep 0.5
termux-torch off
sleep 0.2
termux-torch on
sleep 0.5
termux-torch off

# 3. Giọng nói chào mừng
termux-tts-speak "System Online. Level 10 Clearance granted to Nguyen Viet Huynh."

# 4. Giả vờ quét sinh trắc học
echo -e "\033[1;36m[BIOMETRIC] QUÉT VÂN TAY XÁC THỰC...\033[0m"
# Lệnh này sẽ chờ bạn chạm vân tay (nếu máy có hỗ trợ API vân tay)
# termux-fingerprint

echo -e "\033[1;31m[DANGER] HỆ THỐNG PHÒNG THỦ VẬT LÝ: ĐÃ BẬT.\033[0m"
echo -e "Check PIN... Check CAMERA... Check SENSORS..."

