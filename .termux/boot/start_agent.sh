#!/bin/bash
# TERMUX:BOOT Auto-Startup Script for Agent V409

# Điều hướng đến thư mục gốc của Agent
cd "$(dirname "$0")/../" || exit 1

echo "--- AGENT V409: KHỞI ĐỘNG LẠI TỰ ĐỘNG (TERMUX:BOOT) ---"
# Chạy lại Main Script để kích hoạt lại Cron Job và đảm bảo ổn định
bash main.sh

echo "--- KHỞI ĐỘNG TỰ ĐỘNG HOÀN TẤT ---"

