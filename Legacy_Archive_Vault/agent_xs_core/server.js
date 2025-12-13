const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const sqlite3 = require('sqlite3').verbose();
const bodyParser = require('body-parser');
const os = require('os-utils');
const { exec } = require('child_process');
const path = require('path');

// CẤU HÌNH
const PORT = 8082;
const MOMO_STK = "0522405277";
const FEE = "20,000 VND";

// DATABASE SETUP
const db = new sqlite3.Database('./agent_data.db');
db.serialize(() => {
    db.run(`CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT,
        username TEXT UNIQUE,
        password TEXT,
        bank_stk TEXT,
        ip_address TEXT,
        reg_time TEXT,
        status TEXT DEFAULT 'PENDING' 
    )`);
});

// MIDDLEWARE
app.use(express.static('public'));
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// --- ROUTES ---

// 1. Xử lý Đăng ký & Thu phí
app.post('/register', (req, res) => {
    const { fullname, username, password, bank_stk } = req.body;
    const ip = req.headers['x-forwarded-for'] || req.connection.remoteAddress;
    const time = new Date().toISOString();

    db.run(`INSERT INTO users (fullname, username, password, bank_stk, ip_address, reg_time) VALUES (?, ?, ?, ?, ?, ?)`, 
    [fullname, username, password, bank_stk, ip, time], function(err) {
        if (err) return res.json({ success: false, msg: "Tên tài khoản đã tồn tại!" });
        
        // Trả về ID để client biết
        res.json({ success: true, uid: this.lastID, momo: MOMO_STK, fee: FEE });
    });
});

// 2. Xác nhận Thanh toán (Giả lập - Trong thực tế cần check API Momo)
app.post('/verify_payment', (req, res) => {
    const { uid, trans_code } = req.body;
    // Ở đây Huynh có thể thêm logic check mã giao dịch thật
    // Tạm thời auto-approve để demo
    db.run(`UPDATE users SET status = 'ACTIVE' WHERE id = ?`, [uid], (err) => {
        if(err) return res.json({ success: false });
        res.json({ success: true, redirect: '/core.html' });
    });
});

// 3. API Login cho Core
app.post('/login', (req, res) => {
    const { username, password } = req.body;
    db.get(`SELECT * FROM users WHERE username = ? AND password = ? AND status = 'ACTIVE'`, [username, password], (err, row) => {
        if(row) res.json({ success: true, user: row });
        else res.json({ success: false });
    });
});

// --- SOCKET.IO (REAL-TIME CORE) ---
io.on('connection', (socket) => {
    // Gửi thông số hệ thống
    setInterval(() => {
        os.cpuUsage((v) => {
            socket.emit('sys_stats', {
                cpu: (v * 100).toFixed(1),
                ram: (100 - os.freememPercentage() * 100).toFixed(1)
            });
        });
    }, 2000);

    // Xử lý Chat AI
    socket.on('chat_msg', (msg) => {
        // AI Logic đơn giản
        let reply = "HỆ THỐNG ĐANG PHÂN TÍCH...";
        if(msg.includes("hello")) reply = "AGENT FULL XS: CHÀO MỪNG TRỞ LẠI.";
        if(msg.includes("status")) reply = "TRẠNG THÁI: HOẠT ĐỘNG BÌNH THƯỜNG (SECURE).";
        
        setTimeout(() => socket.emit('ai_reply', reply), 1000);
    });

    // Lệnh Quét Mạng (Fake Demo cho đẹp)
    socket.on('scan_net', () => {
        const nodes = [
            { id: 1, label: 'KERNEL (HOST)', group: 'master' },
            { id: 2, label: 'DEVICE_X1 (192.168.1.5)', group: 'node' },
            { id: 3, label: 'UNKNOWN_IP (192.168.1.12)', group: 'danger' }
        ];
        socket.emit('net_result', nodes);
    });
});

http.listen(PORT, () => console.log(`SERVER RUNNING: http://localhost:${PORT}`));
