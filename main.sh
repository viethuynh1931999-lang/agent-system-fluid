#!/bin/bash
# FAN Agent V409 Master Core (Chỉ chạy Logic, được quản lý bởi Cron)
source logging_core.sh
source acausal_trace.sh
source decision_core.sh
source emotional_state_core.sh

# --- VÒNG LẶP CHÍNH (Được gọi bởi Cron) ---
bash logging_core.sh "INFO" "SYSTEM" "Vòng lặp thực thi bắt đầu. Priority: NORMAL (DECA-CORE RUNNING)"

# Thực thi giả lập logic
# (Gọi các module khác ở đây...)

bash logging_core.sh "INFO" "SYSTEM" "Vòng lặp thực thi HOÀN TẤT. Đang chờ Cron Job tiếp theo."
# Không có lệnh exit/pm2 start/pm2 save. Script tự kết thúc.
