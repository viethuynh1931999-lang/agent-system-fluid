const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const { exec } = require('child_process');
const bodyParser = require('body-parser');

const PORT = 8082;
app.use(express.static('public'));
app.use(bodyParser.json());

io.on('connection', (socket) => {
    socket.on('user_input', (data) => {
        const { msg, role } = data;
        
        // XỬ LÝ LỆNH ADMIN (!cmd)
        if (msg.startsWith('!') || msg.includes('pm2') || msg.includes('df -h')) {
            let cmd = msg;
            if(cmd.startsWith('!')) cmd = cmd.substring(1);
            
            exec(cmd, (err, stdout, stderr) => {
                socket.emit('ai_reply', { msg: stdout || stderr || "[Xong]" });
            });
        }
        else if (msg.includes("quét")) {
             socket.emit('ai_reply', { msg: "Đang gọi module quét mạng..." });
        }
        else {
            socket.emit('ai_reply', { msg: "Đã nhận: " + msg + "\nHệ thống Destiny Grid đang chạy ngầm." });
        }
    });
});

http.listen(PORT, () => console.log(`[CORE UP] http://localhost:${PORT}`));
