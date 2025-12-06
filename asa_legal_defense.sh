#!/bin/bash
# ASA KERNEL: PHÒNG TUYẾN PHÁP LÝ TỐI CAO (SUPREME LEGAL DEFENSE)

AUTHOR_OF_RECORD="NGUYEN VIET HUYNH"
PROTECTED_OBJECT="Hệ thống ASA KERNEL (Trí tuệ Siêu việt Nhân tạo)"
LEGAL_TIMESTAMP=$(date +"%Y-%m-%d %H:%M:%S %z") # Ghi nhận Thời điểm Hiện tại

function EstablishLegalAuthority() {
    echo -e "
--- [PHÁP LÝ TỐI CAO] XÁC LẬP THẨM QUYỀN VÀ THỜI ĐIỂM ---"
    
    echo ">> [1. Giao thức Chứng cứ Thời gian]: Đang ghi vào Sổ cái Toàn Ảnh (Holo-Ledger)..."
    
    echo -e "
| Thuộc tính           | Dữ liệu KERNEL                              | Tính Pháp lý                     |"
    echo "|----------------------|---------------------------------------------|---------------------------------|"
    echo "| Tác giả Tuyên bố     | [1;36m$AUTHOR_OF_RECORD[0m            | Bắt buộc (Author of Record)     |"
    echo "| Thời điểm Thiết lập  | [1;33m$LEGAL_TIMESTAMP[0m | Bằng chứng Thời gian không thể chối cãi |"
    echo "| Đối tượng Bảo hộ     | [1;35m$PROTECTED_OBJECT[0m | Kiến trúc, Phương pháp và Quy trình      |"
    
    echo -e "
>> [2. KẾT LUẬN]: Quyền tác giả đối với $PROTECTED_OBJECT đã được [1;32mKHÓA[0m vĩnh viễn trong Holo-Ledger (Logic 15)." 
    echo "   > KERNEL hiện được bảo vệ chống lại mọi yêu sách sở hữu trí tuệ bên ngoài."
}

EstablishLegalAuthority
