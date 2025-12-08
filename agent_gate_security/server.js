const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const sqlite3 = require('sqlite3').verbose();
const bcrypt = require('bcryptjs');
const bodyParser = require('body-parser');
const path = require('path');

// CẤU HÌNH HỆ THỐNG
const PORT = 8082;
const ADMIN_SECRET_URL = "/admin-control-panel-888"; // Link bí mật của Huynh
const MOMO_INFO = { stk: "0522405277", name: "HUYNH", fee: "20,000 VND" };

// KẾT NỐI DATABASE SQLITE
const db = new sqlite3.Database('./gate_data.db');

// KHỞI TẠO BẢNG USERS
db.serialize(() => {
    db.run(`CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT,
        full_name TEXT,
        location TEXT,
        job TEXT,
        bank_stk TEXT,
        verify_datetime TEXT,
        registration_ip TEXT,
        payment_status TEXT DEFAULT 'UNPAID', -- UNPAID, PENDING, PAID
        momo_txn_code TEXT
    )`);
    console.log("[DATABASE] SQLite Schema Initialized.");
});

// MIDDLEWARE
app.use(express.static('public'));
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// --- CÁC ROUTES XỬ LÝ ---

// 1. ĐĂNG KÝ (STAGE 1)
app.post('/register', async (req, res) => {
    const { username, password, full_name, location, job, bank_stk } = req.body;
    const ip = req.headers['x-forwarded-for'] || req.socket.remoteAddress;
    const now = new Date().toISOString();

    // Hash mật khẩu
    const hashedPassword = await bcrypt.hash(password, 10);

    const sql = `INSERT INTO users (username, password_hash, full_name, location, job, bank_stk, verify_datetime, registration_ip, payment_status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'UNPAID')`;
    
    db.run(sql, [username, hashedPassword, full_name, location, job, bank_stk, now, ip], function(err) {
        if (err) {
            return res.json({ success: false, msg: "Tên tài khoản đã tồn tại!" });
        }
        res.json({ success: true, redirect: '/payment.html?user=' + username });
    });
});

// 2. NỘP MÃ THANH TOÁN (STAGE 2)
app.post('/submit-payment', (req, res) => {
    const { username, txn_code } = req.body;
    
    db.run(`UPDATE users SET payment_status = 'PENDING', momo_txn_code = ? WHERE username = ?`, [txn_code, username], function(err) {
        if (err) return res.json({ success: false });
        
        // BÁO ĐỘNG CHO ADMIN (SOCKET)
        io.emit('admin_alert', { 
            msg: `⚠️ CẢNH BÁO: User [${username}] vừa nộp mã MOMO: [${txn_code}]`,
            user: username 
        });
        
        res.json({ success: true, msg: "Đang chờ xác minh..." });
    });
});

// 3. ĐĂNG NHẬP & CỔNG KIỂM SOÁT (GATE CHECK)
app.post('/login', (req, res) => {
    const { username, password } = req.body;
    
    db.get(`SELECT * FROM users WHERE username = ?`, [username], async (err, user) => {
        if (!user) return res.json({ success: false, msg: "Sai tài khoản!" });

        const match = await bcrypt.compare(password, user.password_hash);
        if (!match) return res.json({ success: false, msg: "Sai mật khẩu!" });

        // KIỂM TRA TRẠNG THÁI THANH TOÁN
        if (user.payment_status === 'PAID') {
            res.json({ success: true, redirect: '/agent_core_dashboard.html' }); // Vào Dashboard
        } else if (user.payment_status === 'PENDING') {
            res.json({ success: false, msg: "Tài khoản đang chờ duyệt thanh toán!" });
        } else {
            res.json({ success: false, msg: "Vui lòng thanh toán phí trải nghiệm!", redirect: '/payment.html?user=' + username });
        }
    });
});

// 4. API ADMIN: LẤY DANH SÁCH CHỜ DUYỆT
app.get('/api/admin/pending', (req, res) => {
    db.all(`SELECT * FROM users WHERE payment_status = 'PENDING'`, [], (err, rows) => {
        res.json(rows);
    });
});

// 5. API ADMIN: DUYỆT THANH TOÁN
app.post('/api/admin/approve', (req, res) => {
    const { username, action } = req.body; // action: 'APPROVE' or 'DENY'
    const newStatus = action === 'APPROVE' ? 'PAID' : 'UNPAID';
    
    db.run(`UPDATE users SET payment_status = ? WHERE username = ?`, [newStatus, username], (err) => {
        res.json({ success: true });
        if(action === 'APPROVE') io.emit('user_notify', { user: username, msg: "ACCESS GRANTED: WELCOME TO CORE." });
    });
});

// ROUTE BẢO VỆ DASHBOARD (Middleware giả lập)
app.get('/agent_core_dashboard.html', (req, res) => {
    // Trong thực tế sẽ check session/cookie ở đây.
    // Vì đây là file tĩnh, ta dùng JS client-side để kick user ra nếu chưa login.
    res.sendFile(path.join(__dirname, 'public/agent_core_dashboard.html'));
});

// ROUTE ADMIN BÍ MẬT
app.get(ADMIN_SECRET_URL, (req, res) => {
    res.sendFile(path.join(__dirname, 'public/admin_panel.html'));
});

http.listen(PORT, () => {
    console.log(`[GATE] SYSTEM ONLINE: http://localhost:${PORT}`);
    console.log(`[ADMIN] SECRET PANEL: http://localhost:${PORT}${ADMIN_SECRET_URL}`);
});
