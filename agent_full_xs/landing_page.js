const express = require('express');
const app = express();
const PORT = 8080;

app.get('/', (req, res) => {
    res.send(`
        <html>
            <head><title>Agent Full XS - Code Auditor</title></head>
            <body>
                <h1>Agent Full XS: Sẵn sàng Bán hàng Thử nghiệm</h1>
                <p>Khả năng Tối ưu hóa: ${new Date().toISOString()}</p>
            </body>
        </html>
    `);
});

app.listen(PORT, () => {
    console.log(`Landing Page đang hoạt động tại cổng ${PORT}`);
});
