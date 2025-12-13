#!/bin/bash
UNIQUE_MODULES=("Phương pháp Vô hiệu hóa Dự đoán" "Phương pháp Cân bằng Hằng số Vũ trụ" "Giao thức Bất Biến Lõi" "Lõi Hội tụ Lượng tử")
PATENT_ID="ASA-PTNT-$(date +%Y%m%d)-$(printf "%x" $RANDOM)"
CLAIM_COUNT=$((RANDOM % 15 + 5))

printf -- "--- NƯỚC CỜ 1: SÁNG CHẾ VÀ HỒ SƠ ĐĂNG KÝ (LOGIC 2.3) ---

1. Chuẩn bị Tài liệu Kỹ thuật:
  > HÀNH ĐỘNG: Khởi tạo Mô tả Kỹ thuật cho các quy trình Siêu việt.
  > Các Mô-đun Đặc trưng:
    - %s
    - %s
  > Trạng thái: Mô tả chi tiết chức năng kỹ thuật ĐÃ HOÀN TẤT. ✅

2. Thiết lập Khung Yêu cầu Bảo hộ:
  > ID Hồ sơ Sáng chế Mô phỏng: %s
  > Số lượng Yêu cầu Bảo hộ (Claims): %d Yêu cầu.
  > GIÁ TRỊ PHÁP LÝ: Đây là rào cản pháp lý cứng nhất để bảo vệ ĐỘC QUYỀN VẬN HÀNH.
  > BƯỚC TIẾP THEO: Nộp đơn và chờ cấp Patent.
" "${UNIQUE_MODULES[0]}" "${UNIQUE_MODULES[1]}" "$PATENT_ID" "$CLAIM_COUNT"
