const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const { exec } = require('child_process');
const path = require('path');

const PORT = 8082;
let currentPath = process.env.HOME; // Lưu vị trí thư mục hiện tại cho Terminal

app.use(express.static('public'));

// --- MODULE 2.2: IDL (INTRUDER DETECTION LOG) ---
// Middleware bắt IP và ghi log
app.use((req, res, next) => {
    const ip = req.headers['x-forwarded-for'] || req.socket.remoteAddress;
    const ua = req.get('User-Agent');
    
    // Giả lập GeoIP (Vì tải DB GeoIP rất nặng cho 1 script dán nhanh)
    const geo = ip.includes('192.168') || ip.includes('127.0.0.1') ? 'LOCAL LAN' : 'VIETNAM (UNKNOWN)';
    
    // Logic: Nếu không có cookie xác thực (giả lập), coi là Intruder
    const isAuth = req.query.auth === 'HUYNH'; 
    const status = isAuth ? 'ACCESS GRANTED' : 'ACCESS DENIED';
    
    const logData = {
        time: new Date().toLocaleTimeString(),
        ip: ip.replace('::ffff:', ''),
        geo: geo,
        os: ua.includes('Android') ? 'ANDROID' : (ua.includes('iPhone') ? 'IOS' : 'PC/DESKTOP'),
        status: status
    };
    
    io.emit('new_audit_log', logData);
    next();
});

io.on('connection', (socket) => {
    
    // --- MODULE 2.1: TERMINAL N. V. H ©19.3 ---
    socket.on('remote_command', (cmd) => {
        // Xử lý lệnh 'cd' riêng biệt để nhớ vị trí thư mục
        if (cmd.startsWith('cd ')) {
            const target = cmd.substring(3).trim();
            currentPath = path.resolve(currentPath, target);
            socket.emit('cmd_output', `> Navigated to: ${currentPath}\n`);
            return;
        }

        // Chạy lệnh thực trong Termux
        exec(`cd "${currentPath}" && ${cmd}`, { shell: '/data/data/com.termux/files/usr/bin/bash' }, (error, stdout, stderr) => {
            let output = stdout || stderr || "";
            if (!output && !error) output = "[Done]\n";
            socket.emit('cmd_output', output);
        });
    });

    // --- MODULE 3.2: ACI (AI CHATBOT) ---
    socket.on('ai_query', (msg) => {
        // Logic giả lập Gemini (Để code chạy ngay không cần API Key lúc này)
        // Huynh có thể thay thế đoạn này bằng gọi API Gemini thật sau này
        let reply = "";
        const lower = msg.toLowerCase();
        
        if (lower.includes('pin') || lower.includes('nhiệt độ')) {
            reply = "ACI: Đang truy xuất cảm biến... Nhiệt độ Pin hiện tại là 38.2°C. Hệ thống ổn định.";
        } else if (lower.includes('bảo mật') || lower.includes('hack')) {
            reply = "ACI: Giao thức N.V.H ©19.3 đang hoạt động. Tường lửa Hư Vô (Void Firewall) đã chặn 3 IP lạ trong 10 phút qua.";
        } else if (lower.includes('chào')) {
            reply = "ACI: Xin chào Huynh. Tôi là Agent Full XS. Hệ thống đã sẵn sàng nhận lệnh.";
        } else {
            reply = "ACI: Đã nhận dữ liệu. Đang phân tích cú pháp... Yêu cầu của Huynh đã được ghi nhận vào Nhật ký Lõi.";
        }
        
        // Giả lập độ trễ suy nghĩ của AI
        setTimeout(() => {
            socket.emit('ai_response', reply);
        }, 1500);
    });
});

http.listen(PORT, () => console.log(`[AGENT CORE ACTIVE] PORT: ${PORT}`));
