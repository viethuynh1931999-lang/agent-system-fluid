const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const os = require('os-utils');

app.use(express.static('public'));

// AI LOG GENERATOR (Tạo hội thoại giả lập)
const aiPhrases = [
    "Đang quét lỗ hổng bảo mật...",
    "Tối ưu hóa luồng dữ liệu nơ-ron...",
    "Kiểm tra tính toàn vẹn hệ thống...",
    "Phát hiện tín hiệu lạ từ cổng 80...",
    "Đồng bộ hóa dữ liệu đám mây...",
    "CPU hoạt động trong ngưỡng an toàn.",
    "Đang mã hóa các gói tin gửi đi...",
    "Hệ thống phòng thủ: KÍCH HOẠT.",
    "Đang chờ lệnh từ Admin..."
];

function getRandomLog() {
    return aiPhrases[Math.floor(Math.random() * aiPhrases.length)];
}

io.on('connection', (socket) => {
    console.log('CLIENT CONNECTED: ' + socket.id);
    
    // Gửi tin nhắn chào mừng
    socket.emit('log', { time: new Date().toLocaleTimeString(), msg: "KẾT NỐI THÀNH CÔNG. AGENT XS ĐANG TRỰC TUYẾN." });

    // Vòng lặp báo cáo trạng thái (mỗi 2 giây)
    const interval = setInterval(() => {
        os.cpuUsage((cpuPercent) => {
            const stats = {
                cpu: (cpuPercent * 100).toFixed(1),
                ram: (100 - os.freememPercentage() * 100).toFixed(1), // % RAM đã dùng
                totalMem: os.totalmem().toFixed(0),
                uptime: os.sysUptime()
            };

            // 30% cơ hội Agent sẽ "nói" gì đó
            if (Math.random() > 0.7) {
                io.emit('log', { time: new Date().toLocaleTimeString(), msg: getRandomLog() });
            }

            io.emit('stats', stats);
        });
    }, 2000);

    socket.on('disconnect', () => {
        clearInterval(interval);
    });
});

const PORT = 8082;
http.listen(PORT, () => {
    console.log(`SERVER RUNNING AT http://localhost:${PORT}`);
});
