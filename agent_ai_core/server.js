const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const os = require('node-os-utils');
const { exec } = require('child_process');
const bodyParser = require('body-parser');

const PORT = 8082;
const ADMIN_USER = "HUYNH"; 
const ADMIN_PASS = "admin";

// Dữ liệu giả lập Database
let users = [];
let chatHistory = [];

app.use(express.static('public'));
app.use(bodyParser.json());

// --- 1. AUTH SYSTEM ---
app.post('/login', (req, res) => {
    const { username, password } = req.body;
    
    // ADMIN CHECK
    if (username === ADMIN_USER && password === ADMIN_PASS) {
        return res.json({ success: true, role: 'ADMIN', redirect: '/core.html?role=ADMIN' });
    }
    
    // USER CHECK (Demo)
    res.json({ success: true, role: 'USER', redirect: '/core.html?role=USER' });
});

// --- 2. SOCKET.IO (REAL-TIME CORE) ---
io.on('connection', (socket) => {
    
    // Gửi thông số hệ thống mỗi 2s
    setInterval(async () => {
        const cpu = await os.cpu.usage();
        const mem = await os.mem.info();
        socket.emit('sys_stats', {
            cpu: cpu.toFixed(1),
            ram: (100 - mem.freeMemPercentage).toFixed(1),
            uptime: os.os.uptime()
        });
    }, 2000);

    // Xử lý Chat / AI Query
    socket.on('user_msg', (msg) => {
        const time = new Date().toLocaleTimeString();
        socket.emit('msg_ack', { msg, time, sender: 'YOU' }); // Hồi âm ngay lập tức

        // GIẢ LẬP AI XỬ LÝ (Thay bằng gọi API Gemini thật ở đây)
        let aiReply = "AGENT CORE: Đang phân tích dữ liệu...";
        let isCmd = false;

        // Phân tích lệnh
        if (msg.startsWith('/')) {
            isCmd = true;
            const cmd = msg.substring(1);
            exec(cmd, (err, stdout, stderr) => {
                const out = stdout || stderr || "[Command executed silently]";
                socket.emit('ai_reply', { msg: out, time: new Date().toLocaleTimeString(), type: 'CMD' });
            });
            return;
        }

        // Logic AI đơn giản
        if (msg.toLowerCase().includes('status')) aiReply = "SYSTEM OPTIMAL. ALL MODULES GREEN.";
        else if (msg.toLowerCase().includes('hello')) aiReply = "GREETINGS, COMMANDER. AWAITING INSTRUCTIONS.";
        else aiReply = `AGENT CORE: Đã nhận dữ liệu "${msg}". Đang tìm kiếm trong Neural Network... (Demo Mode)`;

        // Delay giả lập AI đang gõ
        setTimeout(() => {
            socket.emit('ai_reply', { msg: aiReply, time: new Date().toLocaleTimeString(), type: 'AI' });
        }, 1500);
    });
});

http.listen(PORT, () => console.log(`[AI CORE ONLINE] http://localhost:${PORT}`));
