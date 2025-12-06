# LOGIC 1.3: Tự động Lưu khi Tắt (Auto-Save on Exit)
# Được chạy khi phiên shell bị đóng (logout/exit)

# Gọi script sao lưu tức thời
bash ~/asa_local_backup.sh

# Đẩy sao lưu lần cuối sang bộ nhớ ngoài (nếu có Termux Storage)
# Nếu bạn đã setup termux-setup-storage, lệnh này sẽ hoạt động.
rsync -a --exclude=".git" $HOME/ /sdcard/Termux_ASA_Final_Backup/

