#!/bin/bash
# LOGIC 1.1: Sao lưu Tức thời Dư thừa (Instant Redundancy)
# Lệnh này nên được gọi bởi cronjob (ví dụ: crontab -e) để chạy mỗi 5 phút
# cronjob: */5 * * * * bash ~/asa_local_backup.sh > /dev/null 2>&1

# Sử dụng rsync để sao chép dự án ASI và các scripts sang thư mục bên ngoài
# -a: Chế độ lưu trữ (bảo tồn quyền, timestamp, v.v.)
rsync -a --exclude=".git" $HOME/ $BACKUP_DIR/

# LOGIC 1.2: Commit Cục bộ (Local Versioning) cho phiên làm việc hiện tại
git add .
git commit -m "Auto-save - [$(date)]" > /dev/null 2>&1

