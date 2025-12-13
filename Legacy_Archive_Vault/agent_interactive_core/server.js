const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const os = require('os');
const { exec } = require('child_process');

const PORT = 8082;
app.use(express.static('public'));

// Hàm tính CPU Load
function getCpuLoad() {
    const cpus = os.cpus();
    let user = 0, nice = 0, sys = 0, idle = 0, irq = 0;
    for (let cpu of cpus) {
        user += cpu.times.user; nice += cpu.times.nice;
        sys += cpu.times.sys; idle += cpu.times.idle; irq += cpu.times.irq;
    }
    return { idle, total: user + nice + sys + idle + irq };
}
let startLoad = getCpuLoad();

io.on('connection', (socket) => {
    // 1. REAL-TIME DATA STREAM (Module 3)
    setInterval(() => {
        const endLoad = getCpuLoad();
        const idleDiff = endLoad.idle - startLoad.idle;
        const totalDiff = endLoad.total - startLoad.total;
        const cpuPct = 100 - Math.floor(100 * idleDiff / totalDiff);
        startLoad = endLoad;

        const totalMem = os.totalmem();
        const freeMem = os.freemem();
        const memPct = Math.floor(((totalMem - freeMem) / totalMem) * 100);

        socket.emit('sys_stats', { cpu: cpuPct, ram: memPct });
    }, 1000);

    // 2. AI INTERACTION (Module 1)
    socket.on('user_msg', (msg) => {
        // AI Logic: Phân tích từ khóa
        const lower = msg.toLowerCase();
        let reply = "";
        let delay = 1000; // Thời gian AI "suy nghĩ"

        if (lower.includes('status') || lower.includes('tình trạng')) {
            reply = "HỆ THỐNG HOẠT ĐỘNG BÌNH THƯỜNG.\n> CPU: Ổn định\n> NETWORK: Bảo mật\n> CORE: Online";
        } else if (lower.includes('hello') || lower.includes('chào')) {
            reply = "CHÀO COMMANDER HUYNH. TÔI LÀ AGENT CORE V5.\nTôi có thể giúp gì cho ngài hôm nay?";
        } else if (lower.includes('date') || lower.includes('giờ')) {
            reply = `THỜI GIAN HIỆN TẠI: ${new Date().toLocaleString()}`;
        } else if (lower.startsWith('/')) {
            // Chạy lệnh Termux thật
            exec(msg.substring(1), (err, stdout, stderr) => {
                socket.emit('ai_reply', { msg: stdout || stderr || "[Done]", isCode: true });
            });
            return;
        } else {
            reply = `Đã nhận dữ liệu: "${msg}".\nĐang truy xuất cơ sở dữ liệu Neural... (Đây là AI giả lập, hãy thử lệnh 'status' hoặc '/ls')`;
            delay = 2000;
        }

        // Gửi tín hiệu "AI đang gõ"
        socket.emit('ai_typing');
        
        // Trả lời sau khi suy nghĩ
        setTimeout(() => {
            socket.emit('ai_reply', { msg: reply, isCode: false });
        }, delay);
    });
});

http.listen(PORT, () => console.log(`[CORE ONLINE] http://localhost:${PORT}`));
