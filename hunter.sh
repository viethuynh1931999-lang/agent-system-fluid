#!/bin/bash
G='\e[32m'; Y='\e[33m'; R='\e[31m'; RESET='\e[0m'

echo -e "${Y}>>> ĐANG QUÉT TÌM FILE GOLDEN CORE TRÊN ĐIỆN THOẠI...${RESET}"

# Định nghĩa các thư mục cần tìm
SEARCH_DIRS="$HOME/storage/downloads $HOME/storage/documents $HOME/storage/shared $HOME/storage/external-1"

# Tìm kiếm file .tar.gz có chứa từ khóa 'FAN' hoặc 'GOLDEN'
FOUND_FILES=$(find $SEARCH_DIRS -type f \( -name "*FAN*.tar.gz" -o -name "*GOLDEN*.tar.gz" \) 2>/dev/null)

if [ -z "$FOUND_FILES" ]; then
    echo -e "${R}[X] KHÔNG TÌM THẤY FILE NÀO KHỚP.${RESET}"
    echo "Hãy kiểm tra lại xem bạn đã tải file về chưa hoặc file có bị xóa không."
else
    echo -e "${G}[✓] ĐÃ TÌM THẤY CÁC FILE TIỀM NĂNG:${RESET}"
    echo "$FOUND_FILES"
    
    # Lấy file đầu tiên tìm thấy để khôi phục
    TARGET_FILE=$(echo "$FOUND_FILES" | head -n 1)
    echo -e "\n${Y}>>> Đang thử khôi phục file: $TARGET_FILE${RESET}"
    
    # Copy về Home và Giải nén
    cp "$TARGET_FILE" $HOME/
    FILENAME=$(basename "$TARGET_FILE")
    tar -xzvf "$FILENAME"
    
    # Chạy Restore nếu có script
    if [ -f "restore.sh" ]; then
        bash restore.sh "$FILENAME"
    else
        echo -e "${Y}Không thấy restore.sh, nhưng đã giải nén thành công.${RESET}"
    fi
fi
