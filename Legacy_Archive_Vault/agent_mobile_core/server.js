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

app.use(express.static('public'));
app.use(bodyParser.json());

app.post('/login', (req, res) => {
    const { username, password } = req.body;
    if (username === ADMIN_USER && password === ADMIN_PASS) {
        return res.json({ success: true, redirect: '/core.html?role=ADMIN' });
    }
    res.json({ success: true, redirect: '/core.html?role=USER' });
});

io.on('connection', (socket) => {
    // Gửi thông số mỗi 2s
    setInterval(async () => {
        const cpu = await os.cpu.usage();
        socket.emit('sys_stats', { cpu: cpu.toFixed(1) });
    }, 2000);

    socket.on('user_msg', (msg) => {
        socket.emit('msg_ack', { msg, time: new Date().toLocaleTimeString(), sender: 'YOU' });
        
        // Xử lý lệnh
        if (msg.startsWith('/')) {
            exec(msg.substring(1), (err, stdout, stderr) => {
                const out = stdout || stderr || "[Done]";
                socket.emit('ai_reply', { msg: out, type: 'CMD' });
            });
            return;
        }

        // AI Demo Response
        setTimeout(() => {
            socket.emit('ai_reply', { msg: "AGENT: Received. Processing logic for mobile interface...", type: 'AI' });
        }, 1000);
    });
});

http.listen(PORT, () => console.log(`[MOBILE CORE ONLINE] http://localhost:${PORT}`));
