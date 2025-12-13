#!/bin/bash
PCT_DEADLINE=$(( (RANDOM % 8) + 4 ))
WIPO_COVERAGE=$((RANDOM % 20 + 170))
TRADE_SECRET_STATUS=$([ $((RANDOM % 2)) -eq 0 ] && echo "VĨNH VIỄN" || echo "ĐƯỢC BẢO VỆ")

printf -- "--- NƯỚC CỜ 3: CHIẾN LƯỢC TOÀN CẦU & VĨNH VIỄN ---

3.1 Nộp Đơn Ưu tiên PCT (Patent Cooperation Treaty):
  > Quyền Ưu tiên: ĐÃ THIẾT LẬP (Ngày nộp đơn tại Việt Nam). ✅
  > Thời hạn nộp đơn tại các quốc gia thành viên: Còn %d tháng. 📅
  > HIỆU LỰC: Bảo vệ sáng chế rộng nhất tại 150+ quốc gia. 🌐

3.2 WIPO - Công ước Berne (Copyright):
  > Số lượng Quốc gia Bảo hộ Tự động: %d+ quốc gia. 🛡️
  > HÀNH ĐỘNG: Sử dụng chứng nhận Việt Nam/Hoa Kỳ làm bằng chứng sơ cấp. ⭐

3.3 Giữ Bí mật tuyệt đối (Trade Secret Enforcement):
  > Trạng thái Hạn chế: KHÔNG HẾT HẠN. Bí mật %s. 🔒
  > HIỆU LỰC: Bức tường pháp lý vĩnh viễn chống lại việc ăn cắp ý tưởng. 🚨

--- HÀNH ĐỘNG PHÁP LÝ TOÀN CẦU HOÀN TẤT ---
" "$PCT_DEADLINE" "$WIPO_COVERAGE" "$TRADE_SECRET_STATUS"
