const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const { exec } = require('child_process');
const os = require('node-os-utils');
const bodyParser = require('body-parser');

const PORT = 8082;
const ADMIN_KEY = "admin"; // Pass đơn giản cho demo

app.use(express.static('public'));
app.use(bodyParser.json());

// --- XÁC THỰC ---
app.post('/login', (req, res) => {
    const { pass } = req.body;
    if (pass === ADMIN_KEY) res.json({ success: true, role: 'ADMIN' });
    else res.json({ success: false });
});

io.on('connection', (socket) => {
    
    // 1. MONITOR STREAM (Gửi thông số mỗi 2s)
    setInterval(async () => {
        const cpu = await os.cpu.usage();
        socket.emit('sys_stats', { cpu: cpu.toFixed(1) });
    }, 2000);

    // 2. XỬ LÝ TIN NHẮN TRUNG TÂM (CORE LOGIC)
    socket.on('input_entry', (data) => {
        const { msg, role } = data;
        
        // A. CHẾ ĐỘ LỆNH (COMMAND MODE) - Bắt đầu bằng '/'
        if (msg.startsWith('/')) {
            if (role !== 'ADMIN') {
                socket.emit('log_response', { type: 'ERR', content: 'ACCESS DENIED: ADMIN ONLY' });
                return;
            }
            
            const cmd = msg.substring(1); // Bỏ dấu '/'
            socket.emit('log_response', { type: 'CMD_ECHO', content: `[EXEC] $ ${cmd}` });

            exec(cmd, (err, stdout, stderr) => {
                const output = stdout || stderr || "[Command Executed Successfully]";
                socket.emit('log_response', { type: 'CMD_RES', content: output });
            });
        }
        
        // B. CHẾ ĐỘ QUẢN TRỊ (MACRO MODE) - Bắt đầu bằng '!'
        else if (msg.startsWith('!')) {
            if (role !== 'ADMIN') return;
            const macro = msg.substring(1).toUpperCase();
            
            if (macro === 'RESTART') {
                socket.emit('log_response', { type: 'SYS', content: 'RESTARTING AGENT SERVICES...' });
                exec('pm2 restart all');
            } else if (macro === 'CLEAN') {
                socket.emit('log_response', { type: 'SYS', content: 'LOGS FLUSHED.' });
                exec('pm2 flush');
            } else if (macro === 'NETSCAN') {
                 socket.emit('log_response', { type: 'SYS', content: 'SCANNING NETWORK NEIGHBORS...' });
                 exec('ip neigh', (e, out) => socket.emit('log_response', { type: 'CMD_RES', content: out }));
            }
        }

        // C. CHẾ ĐỘ AI (CHAT MODE) - Mặc định
        else {
            socket.emit('log_response', { type: 'USER', content: msg });
            
            // Giả lập AI suy nghĩ
            setTimeout(() => {
                let aiRep = "AGENT: Đang phân tích dữ liệu...";
                if (msg.toLowerCase().includes('status')) aiRep = "SYSTEM OPTIMAL. CORE ONLINE.";
                else if (msg.toLowerCase().includes('ip')) exec('curl ifconfig.me', (e,o)=> socket.emit('log_response', {type:'AI', content:`PUBLIC IP: ${o}`}));
                else aiRep = `AGENT: Đã ghi nhận "${msg}". Đang tìm kiếm giải pháp trong Database...`;
                
                if(!msg.toLowerCase().includes('ip')) socket.emit('log_response', { type: 'AI', content: aiRep });
            }, 800);
        }
    });
});

http.listen(PORT, () => console.log(`[COMMANDER ONLINE] http://localhost:${PORT}`));
