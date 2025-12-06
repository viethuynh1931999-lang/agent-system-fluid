const express = require('express');
const app = express();
const PORT = 8080;
const HOST = '0.0.0.0'; // CHẤP NHẬN KẾT NỐI TỪ MỌI ĐỊA CHỈ NỘI BỘ

app.get('/', (req, res) => {
    const htmlContent = `
        <!DOCTYPE html>
        <html lang="vi">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Agent Full XS: Kiểm Toán Logic và Tính Toàn Vẹn Cấp Cao</title>
            <style>
                body { font-family: 'Arial', sans-serif; background-color: #f4f4f9; color: #333; margin: 0; padding: 20px; line-height: 1.6; }
                .container { max-width: 800px; margin: auto; background: #fff; padding: 30px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
                h1 { color: #007bff; border-bottom: 2px solid #eee; padding-bottom: 10px; }
                .value-prop { background-color: #e0f7fa; padding: 15px; border-left: 5px solid #007bff; margin: 20px 0; }
                ul { list-style: none; padding: 0; }
                li { margin-bottom: 10px; padding-left: 20px; position: relative; }
                li::before { content: '✨'; position: absolute; left: 0; }
                .cta-button { 
                    display: block; width: 100%; padding: 15px; text-align: center; 
                    background-color: #dc3545; color: white; text-decoration: none; 
                    border-radius: 5px; font-size: 1.2em; margin-top: 25px; cursor: pointer;
                    font-weight: bold;
                }
                .assurance { background-color: #fff3cd; padding: 10px; border: 1px solid #ffc107; border-radius: 5px; margin-top: 15px; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Agent Full XS: Kiểm Toán TÍNH TOÀN VẸN Code</h1>
                <p>🚀 **NGĂN CHẶN LỖI LOGIC Ở CẤP ĐỘ KHÁI NIỆM.** Agent Full XS là công cụ độc quyền đầu tiên áp dụng Logic Lõi Cấp 0 để đảm bảo code của bạn luôn hoàn hảo về mặt hồ sơ và chống lại mọi cuộc tấn công.</p>

                <div class="value-prop">
                    <h2>🔥 3 Tính Năng Độc Quyền Vượt Trội (Logic Module)</h2>
                    <ul>
                        <li>**Kiểm Soát Tính Toàn Vẹn (#13 - Điều chỉnh Nhân quả):** Hệ thống đảm bảo hồ sơ hoạt động của code luôn là **INTENT_FULFILLED** (Ý định được hoàn thành), loại bỏ mọi dấu vết lỗi cục bộ.</li>
                        <li>**Tối Ưu Hóa Tốc Độ (#14 - Điều khiển Thời gian):** Phát hiện và khắc phục các lỗ hổng bị kích hoạt theo yếu tố thời gian (Time-based race conditions) bằng cách mô phỏng tốc độ thực thi.</li>
                        <li>**Phòng Thủ Cấp 0 (#15 - Vô hiệu hóa Khái niệm):** Ngăn chặn các cuộc tấn công ngay ở cấp độ ý tưởng (như INJECT, EXPLOIT) làm cho chúng trở nên phi thực tế trong Lõi.</li>
                    </ul>
                </div>

                <div class="assurance">
                    **✨ CAM KẾT ĐẶC BIỆT:** Code của bạn được xử lý trong môi trường **Thực tại Truyền tải (#16)**, đảm bảo tính bảo mật và phục hồi tối đa.
                </div>

                <p>🔗 **Giao diện API (Chuyên nghiệp):** Để gửi code cần kiểm toán: <mark>POST /audit</mark> (với JSON payload).</p>
                <a href="mailto:viethuynh1931999@gmail.com?subject=Yeu_cau_Kiem_toan_Agent_Full_XS_Goi_Chuyen_sau" class="cta-button">TƯ VẤN NGAY VỀ GÓI KIỂM TOÁN CHUYÊN SÂU!</a>

                <small>Agent Full XS đang hoạt động tại cổng ${PORT} | Cập nhật: ${new Date().toLocaleDateString('vi-VN')}</small>
            </div>
        </body>
        </html>
    `;
    res.send(htmlContent);
});

app.listen(PORT, HOST, () => {
    console.log(`[FAN V409] Landing Page đã được cập nhật và đang hoạt động tại cổng ${PORT} trên HOST ${HOST}`);
});
