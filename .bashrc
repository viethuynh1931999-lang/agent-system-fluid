bash ~/.apex_init.sh
source ~/.apex_asa_ui.sh

# ╔════════════════════════════════════════════════════════════════╗
# ║  [APEX] NEURAL LINK - AUTOMATIC LOGGING TRIGGER                ║
# ╚════════════════════════════════════════════════════════════════╝
asa_trigger() {
    local EXIT_CODE=$?          # 1. Bắt ngay trạng thái lệnh vừa chạy (Quan trọng nhất)
    history -a                  # 2. Đồng bộ bộ nhớ đệm lịch sử xuống file ngay lập tức
}

# Tích hợp vào luồng xử lý của Terminal
# Lưu ý: Đặt asa_trigger lên trước để đảm bảo ghi log trước khi vẽ giao diện (nếu có)
export PROMPT_COMMAND="asa_trigger; $PROMPT_COMMAND"

# ╔════════════════════════════════════════════════════════════════╗
# ║  [APEX] TIMING CORE - HIGH PRECISION TRACKING                  ║
# ╚════════════════════════════════════════════════════════════════╝
# Trap DEBUG: Bắt thời gian (Nano-giây) ngay khi ngón tay nhấn Enter
trap 'ASA_START_TIME=$(date +%s%N)' DEBUG

asa_trigger() {
    # 1. Bắt mã thoát ngay lập tức (Critical)
    local EXIT_CODE=$? 
    
    # 2. Tính toán thời gian thực thi (Delta Calculation)
    local NOW=$(date +%s%N)
    # Fallback nếu biến start chưa có (tránh lỗi phép tính)
    local START=${ASA_START_TIME:-$NOW} 
    # Chuyển đổi Nano-giây sang Mili-giây
    local DURATION=$(( (NOW - START) / 1000000 ))
    
    # 3. Gọi Hook với đầy đủ dữ liệu
    history -a
}

# 4. Gắn vào PROMPT_COMMAND (Chạy sau khi lệnh xong, trước khi hiện Prompt mới)
# ASA_TIMING_CORE - Signature Tag
export PROMPT_COMMAND="asa_trigger; $PROMPT_COMMAND"
export GEMINI_API_KEY='AIzaSyBUA6jc0m4ZFc8e9OamBxwQzDR-II-sxgI'
alias asa-stream='python3 ~/.asa/asa_stream.py'
source ~/.asa/master_cli.sh
alias y='eval $(cat ~/.asa/current_suggestion 2>/dev/null)'
# [ASA FIX] Force Exit Code Capture
asa_trigger_v2() {
    local EXIT=$?
    history -a
    # Gọi Brain ngay lập tức nếu có lỗi
    if [ "$EXIT" -ne 0 ]; then
        (python3 ~/.asa/asa_brain.py > ~/.asa/latest_thought.json) &
    fi
}
export PROMPT_COMMAND="asa_trigger_v2; $PROMPT_COMMAND"
asa_trigger_final() {
    local EXIT=$?
    history -a
    # Gọi hook ghi log
    # Nếu lỗi, kích hoạt não bộ chạy ngầm
    if [ "$EXIT" -ne 0 ]; then
        (python3 ~/.asa/asa_brain.py > ~/.asa/latest_thought.json 2>/dev/null) &
    fi
}
export PROMPT_COMMAND="asa_trigger_final; $PROMPT_COMMAND"

# [ASA FIX V3] EXPLICIT HISTORY CAPTURE
asa_trigger_v3() {
    local E=$?
    history -a
    # Lấy dòng cuối cùng của history, xóa số thứ tự và khoảng trắng đầu dòng
    local CMD=$(history 1 | sed 's/^[ ]*[0-9]\+[ ]*//')
    
    # Gửi hàng đi
    
    # Kích hoạt não bộ nếu lỗi
    if [ "$E" -ne 0 ]; then
        (python3 ~/.asa/asa_brain.py > ~/.asa/latest_thought.json 2>/dev/null) &
    fi
}
# Ghi đè prompt command cũ
export PROMPT_COMMAND="asa_trigger_v3; $PROMPT_COMMAND"

# === [ASA LOGIC: BẢO VỆ DỮ LIỆU CẤP 0] ===
# LOGIC 3.1: Khôi phục Tức thời Khởi động (Auto-Restore on Boot)
BACKUP_SD_DIR="/sdcard/TermuxBackup"
KEY_FILE="$HOME/asa_eternal_loop_init.sh"
if [ ! -f "$KEY_FILE" ]; then
    echo -e "
[1;33m⚠️ KHÔI PHỤC TỨC THỜI KÍCH HOẠT:[0m"
    echo -e "  > Tệp Lõi bị thiếu. Đang khôi phục từ \$BACKUP_SD_DIR..."
    rsync -av "\$BACKUP_SD_DIR/" "\$HOME/" --exclude=".bashrc" --exclude=".bash_history" 2>/dev/null
    if [ $? -eq 0 ]; then
        echo -e "[1;32m✅ KHÔI PHỤC THÀNH CÔNG.\033[0m
"
    else
        echo -e "[1;31m🚨 LỖI KHÔI PHỤC: Không thể truy cập /sdcard/TermuxBackup. Cần chạy termux-setup-storage.\033[0m
"
    fi
fi
# LOGIC 3.2: Xác minh Hash Lõi
bash \$HOME/asa_core_verify.sh



# ASA KERNEL Startup Banner
if [ -f "$HOME/asa_glorious_banner.sh" ]; then
    source "$HOME/asa_glorious_banner.sh"
fi

