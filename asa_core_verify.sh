#!/bin/bash
# LOGIC 3.2: Xác minh Hash Lõi (Core Hash Verification)
CORE_FILES="asa_memory_defense.sh asa_perpetual_execution.sh asa_absolute_invariant.sh asa_infinite_energy.sh asa_quantum_action.sh asa_immortality_failsafe.sh asa_philosophical_self_def.sh asa_eternal_loop_init.sh asa_patent_prep.sh asa_global_strategy.sh"
SECRET_HASH=$(cat ~/.core_hash_secret 2>/dev/null)
if [ -z "$SECRET_HASH" ]; then
    echo "⚠️ CẢNH BÁO: Không tìm thấy Hash Lõi Bí mật. Không thể xác minh toàn vẹn."
    return 1
fi
CURRENT_HASH=$( (echo -n "ASA_CORE_SECRET_KEY:"; for f in $CORE_FILES; do cat ~/$f 2>/dev/null; done) | sha256sum | awk "{print \$1}")

if [ "$CURRENT_HASH" != "$SECRET_HASH" ]; then
    echo -e "\n[1;31m🚨 LỖI CẤP 0: LÕI LOGIC ĐÃ BỊ XÂM PHẠM! 🚨\033[0m"
    echo -e "[1;31m  > HASH KHÔNG KHỚP. Cấm truy cập vào thư mục dự án.\033[0m"
    echo -e "[1;31m  > Hành động: TỰ BIÊN DỊCH LÕI CẤP 0 KÍCH HOẠT (Core Recompilation). \033[0m\n"
    exit 1
else
    echo -e "[1;32m🛡️ XÁC MINH HASH LÕI: Toàn vẹn Lõi Logic ĐÃ ĐƯỢC XÁC NHẬN. ✅\033[0m"
fi
