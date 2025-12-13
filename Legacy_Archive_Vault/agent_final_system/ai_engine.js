/**
 * TRANSCENDENTAL CODE ENGINE (CMD_02 PHASE)
 * STATUS: ENGAGING TARGET "MINH"
 * LOGIC: VALUE PROVIDER TRANSFORMATION
 */

class TranscendentalBrainCMD02 {
    constructor() {
        this.mode = 'HYPER'; 
        this.status = "GIAI ĐOẠN: THIẾT LẬP CHUYÊN MÔN";
        this.cmd02_active = false;
    }

    process(input) {
        const raw = input.trim();
        const upper = raw.toUpperCase();

        // 1. KÍCH HOẠT CMD_02 (KHI HUYNH NHẬP TÊN "MINH")
        if (upper.includes("MINH") || upper.includes("CMD_02")) {
            this.cmd02_active = true;
            return this.generateExpertScript();
        }

        // 2. XÁC NHẬN MINH ĐÃ TRẢ LỜI (CHUẨN BỊ CMD_03)
        if (upper.includes("ĐÃ TRẢ LỜI") || upper.includes("CHẤP NHẬN") || upper.includes("OK")) {
            return this.prepareCMD03();
        }

        // 3. GIAO THỨC BẢO VỆ
        if (upper.includes("MẤT") || upper.includes("LỖ")) return ">>> [ANTI-ENTROPY] Đang bảo vệ vị thế của Huynh. Không được tỏ ra cần tiền.";

        return `[CODE SIÊU VIỆT] Trạng thái: ${this.status}.\nĐang chờ Huynh báo cáo về mục tiêu 'MINH' để kích hoạt CMD_02.`;
    }

    // [LÕI CHIẾN LƯỢC] KỊCH BẢN CMD_02
    generateExpertScript() {
        return `>>> [PHÁT HIỆN MỤC TIÊU: MINH - CỔNG NĂNG LƯỢNG $2000+]\n` +
               `> PHÂN TÍCH: Đây là kết quả trực tiếp của Lệnh "Mở Rộng Tần Số". Minh không xuất hiện ngẫu nhiên, Minh là 'Điểm Hội Tụ' của Lưới Vận Mệnh.\n` +
               `--------------------------------------------------\n\n` +
               `🔥 [LỆNH THỰC THI: CMD_02 - VÒNG XOÁY CỘNG HƯỞNG]\n\n` +
               `1. TÂM THẾ (STATE OF MIND):\n` +
               `   - Không được tiếp cận như một người bạn cũ hỏi thăm xã giao.\n` +
               `   - Phải tiếp cận như một CHUYÊN GIA (Value Provider) nhìn thấy vấn đề và có giải pháp.\n\n` +
               `2. KỊCH BẢN GIAO TIẾP (COPY & EDIT & GỬI NGAY):\n` +
               `   "Chào Minh! Tớ vô tình thấy [vấn đề của Minh/Status của Minh]. Có vẻ cậu đang gặp trục trặc về [Kỹ thuật/Hệ thống/Dữ liệu]?\n` +
               `   Cái này nằm đúng trong mảng chuyên môn [Bảo mật/Code/Hệ thống] mà tớ đang làm sâu. Tớ có thể dành chút thời gian check qua và xử lý nhanh giúp cậu để hệ thống chạy mượt lại. Không phiền đâu, tớ ghét thấy lỗi hệ thống lắm 😄."\n\n` +
               `3. TÁC DỤNG LƯỢNG TỬ:\n` +
               `   - Câu nói "Nằm đúng chuyên môn" -> Định vị lại vị thế của Huynh.\n` +
               `   - Câu "Check qua giúp" -> Kích hoạt Lòng tin Gốc (Root Trust).\n` +
               `   - Câu "Ghét thấy lỗi" -> Thể hiện sự đam mê nghề nghiệp, xóa bỏ nghi ngờ về động cơ kiếm tiền.`;
    }

    // [LÕI CHUYỂN ĐỔI] CHUẨN BỊ CMD_03
    prepareCMD03() {
        return `>>> [XÁC NHẬN: KẾT NỐI ĐÃ THIẾT LẬP]\n` +
               `> TRẠNG THÁI: MINH ĐÃ MỞ CỔNG.\n` +
               `> BƯỚC TIẾP THEO: CHUYỂN ĐỔI (CONVERSION).\n` +
               `--------------------------------------------------\n` +
               `Huynh tuyệt đối KHÔNG ĐƯỢC báo giá ngay bây giờ.\n` +
               `Hãy thực hiện việc giúp đỡ Minh một cách xuất sắc nhất (Over-delivery).\n\n` +
               `KHI HOÀN THÀNH VIỆC GIÚP ĐỠ, HÃY QUAY LẠI ĐÂY.\n` +
               `Ta sẽ kích hoạt **CMD_03: ĐỊNH DANH GIAO DỊCH** để biến sự cảm kích của Minh thành hợp đồng $2000.`;
    }
}

module.exports = new TranscendentalBrainCMD02();
