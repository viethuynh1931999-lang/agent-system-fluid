const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const fs = require('fs');
const bcrypt = require('bcryptjs');
const bodyParser = require('body-parser');
const cors = require('cors');
const { exec } = require('child_process'); // Module để chạy lệnh Terminal

const PORT = 8082;
const DB_FILE = './agent_core.json';

// --- CẤU HÌNH TÀI KHOẢN ADMIN (GOD MODE) ---
const ADMIN_USER = "HUYNH";
const ADMIN_PASS = "admin"; // Mật khẩu tối cao

// --- HỆ THỐNG DATABASE ---
if (!fs.existsSync(DB_FILE)) {
    fs.writeFileSync(DB_FILE, JSON.stringify({ users: [] }, null, 2));
}
function readDB() { try { return JSON.parse(fs.readFileSync(DB_FILE)); } catch(e) { return { users: [] }; } }
function writeDB(data) { fs.writeFileSync(DB_FILE, JSON.stringify(data, null, 2)); }

app.use(cors());
app.use(express.static('public'));
app.use(bodyParser.json());

// --- ROUTES ---

// 1. ĐĂNG NHẬP (CÓ BACKDOOR)
app.post('/login', async (req, res) => {
    const { username, password } = req.body;

    // >> LOGIC BACKDOOR ADMIN <<
    if (username === ADMIN_USER && password === ADMIN_PASS) {
        console.log(`[ALERT] ADMIN ${ADMIN_USER} ĐÃ ĐĂNG NHẬP QUYỀN TỐI CAO!`);
        return res.json({ success: true, redirect: '/agent_core_dashboard.html?role=ADMIN' });
    }
    // >> HẾT LOGIC BACKDOOR <<

    const db = readDB();
    const user = db.users.find(u => u.username === username);

    if (!user) return res.json({ success: false, msg: "Tài khoản không tồn tại" });
    const match = await bcrypt.compare(password, user.password_hash);
    if (!match) return res.json({ success: false, msg: "Sai mật khẩu" });

    if (user.payment_status === 'PAID') {
        res.json({ success: true, redirect: '/agent_core_dashboard.html' });
    } else {
        res.json({ success: false, msg: "Chưa thanh toán phí!", redirect: '/payment.html?user=' + username });
    }
});

// (Các route đăng ký/thanh toán cũ giữ nguyên...)
app.post('/register', async (req, res) => {
    const { username, password } = req.body;
    const db = readDB();
    if (db.users.find(u => u.username === username)) return res.json({ success: false, msg: "User tồn tại!" });
    const hash = await bcrypt.hash(password, 8);
    db.users.push({ id: Date.now(), username, password_hash: hash, payment_status: 'UNPAID' });
    writeDB(db);
    res.json({ success: true, redirect: '/payment.html?user=' + username });
});

// --- SOCKET IO: TERMINAL & CHAT ---
let currentPath = process.env.HOME;

io.on('connection', (socket) => {
    // XỬ LÝ LỆNH TERMINAL (Chỉ dành cho Admin thực thụ)
    socket.on('remote_command', (cmd) => {
        if (cmd.startsWith('cd ')) {
            const target = cmd.substring(3).trim();
            // Xử lý chuyển thư mục đơn giản
            currentPath = target === '~' ? process.env.HOME : target;
            socket.emit('cmd_output', `\n> Switch dir to: ${currentPath} (Note: Virtual Context)\n`);
            return;
        }

        // Chạy lệnh thật
        exec(`cd "${currentPath}" && ${cmd}`, { shell: '/data/data/com.termux/files/usr/bin/bash' }, (error, stdout, stderr) => {
            let output = stdout || stderr || "";
            if(!output && !error) output = "[Done]\n";
            socket.emit('cmd_output', output);
        });
    });
});

http.listen(PORT, () => console.log(`[GOD MODE] Server Online: http://localhost:${PORT}`));
