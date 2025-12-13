const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const os = require('os-utils');
const { exec } = require('child_process');
const multer = require('multer');
const fs = require('fs');
const path = require('path');

// CẤU HÌNH
const PORT = 8082;
const PASSWORD = "admin"; // MẬT KHẨU MẶC ĐỊNH

// Cấu hình Upload File
const storage = multer.diskStorage({
    destination: './public/uploads/',
    filename: (req, file, cb) => cb(null, file.originalname)
});
const upload = multer({ storage: storage });

app.use(express.static('public'));
app.use(express.json());

// API: Upload File
app.post('/upload', upload.single('secretFile'), (req, res) => {
    res.json({ msg: "Upload thành công!", file: req.file.filename });
    io.emit('file_update'); // Báo client cập nhật list
});

// API: Lấy danh sách file
app.get('/files', (req, res) => {
    fs.readdir('./public/uploads', (err, files) => {
        res.json(files || []);
    });
});

// SOCKET IO: Trái tim thời gian thực
io.on('connection', (socket) => {
    let isAuthenticated = false;

    // 1. Xử lý Đăng nhập
    socket.on('auth', (pass) => {
        if (pass === PASSWORD) {
            isAuthenticated = true;
            socket.emit('auth_success');
            startMonitoring(socket);
        } else {
            socket.emit('auth_fail');
        }
    });

    // 2. Xử lý Lệnh Điều khiển (Remote Controller)
    socket.on('cmd_exec', (command) => {
        if (!isAuthenticated) return;
        console.log("EXEC: " + command);
        exec(command, (error, stdout, stderr) => {
            socket.emit('cmd_result', { cmd: command, out: stdout || stderr || "Đã thực thi (Không có output)" });
        });
    });

    // 3. Quét Mạng (Network Map Logic)
    socket.on('scan_network', () => {
        if (!isAuthenticated) return;
        // Dùng lệnh 'ip neigh' để xem thiết bị trong mạng LAN (nhẹ hơn nmap)
        exec('ip neigh', (err, stdout) => {
            const devices = [];
            if(stdout) {
                const lines = stdout.split('\n');
                lines.forEach(line => {
                    const parts = line.split(' ');
                    if(parts.length > 4) {
                        devices.push({ ip: parts[0], mac: parts[4], status: 'REACHABLE' });
                    }
                });
            }
            // Thêm chính thiết bị này (Router/Gateway giả lập)
            devices.unshift({ ip: 'HOST (TERMUX)', status: 'MASTER' });
            socket.emit('network_data', devices);
        });
    });
});

function startMonitoring(socket) {
    // Gửi thông số CPU/RAM mỗi 2s
    setInterval(() => {
        os.cpuUsage((v) => {
            socket.emit('stats', { 
                cpu: (v*100).toFixed(1),
                ram: (100-os.freememPercentage()*100).toFixed(1)
            });
        });
    }, 2000);
}

http.listen(PORT, () => console.log(`SYSTEM ONLINE: http://localhost:${PORT}`));
