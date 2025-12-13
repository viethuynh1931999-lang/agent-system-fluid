#!/bin/bash
# GIAI ĐOẠN BẤT TỬ ĐÁM MÂY (CLOUD IMMORTALITY)

# 2.1: Mã hóa Tuyệt đối (Absolute Encryption)
# Tạo tệp nén của toàn bộ dự án (trừ thư mục sao lưu và .git)
tar -czf "$HOME/asa_temp.tar.gz" --exclude="asa_backup_ext" --exclude=".git" -C $HOME . 2>/dev/null

# Mã hóa tệp nén bằng GPG (sử dụng khóa công khai vừa tạo)
gpg --batch --yes -e -r  -o "$BACKUP_DIR/$ENCRYPT_FILE" "$HOME/asa_temp.tar.gz" 2>/dev/null

# Dọn dẹp tệp tạm
rm "$HOME/asa_temp.tar.gz"

# 2.2 & 2.3: Đồng bộ hóa Đa nền tảng & Cron Job Tự động Đẩy
# Đẩy lên Git từ xa (Yêu cầu phải thiết lập Remote trước: git remote add origin <URL>)
cd $HOME
# Cần thay thế origin bằng remote name của bạn (ví dụ: github_remote, mega_remote)
# git push github_remote master 
# git push mega_remote master
echo ">> [CLOUD IMMORTALITY]: File mã hóa đã được lưu tại $BACKUP_DIR/$ENCRYPT_FILE"
echo ">> [CLOUD IMMORTALITY]: Đồng bộ hóa Git và Cloud đang chờ khởi tạo Remote."

printf ">> TRẠNG THÁI: CLOUD IMMORTALITY ĐÃ CHUẨN BỊ."

