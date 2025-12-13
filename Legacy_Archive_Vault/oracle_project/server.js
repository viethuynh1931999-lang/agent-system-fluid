const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const os = require('os-utils');
const { exec } = require('child_process');

const PORT = 8082;
app.use(express.static('public'));

// --- ONTOLOGICAL STATE (Trạng thái Bản thể) ---
let SYSTEM_STATE = {
    entropy: 0,           // Mức độ hỗn loạn (dựa trên CPU)
    harmony_freq: 5000,   // Tần số Hài hòa (L11)
    veto_rate: 0,         // Tỷ lệ Phủ quyết (Xung đột)
    is_glitching: false,  // Trạng thái Glitch
    battery_temp: 30,     // Nhiệt độ Pin
    void_shield: false    // Trạng thái Sentinel
};

// --- VOID SENTINEL (Vệ binh Hư vô - L5) ---
const ip_tracker = {};
const BLOCK_THRESHOLD = 5; // 5 lần request/phút -> BLOCK

app.use((req, res, next) => {
    const ip = req.ip || req.connection.remoteAddress;
    
    // Logic Sentinel
    if (!ip_tracker[ip]) ip_tracker[ip] = { count: 0, time: Date.now() };
    if (Date.now() - ip_tracker[ip].time > 60000) ip_tracker[ip] = { count: 0, time: Date.now() }; // Reset sau 1p
    
    ip_tracker[ip].count++;

    if (ip_tracker[ip].count > BLOCK_THRESHOLD) {
        SYSTEM_STATE.void_shield = true;
        io.emit('sentinel_alert', { ip: ip, action: 'INITIATE_VOID_ATTACK' });
        console.log(`[SENTINEL] BLOCKED IP: ${ip} (Reason: L5_EVENT_HORIZON_BREACH)`);
        return res.status(403).send("<h1>VOID FIREWALL: ACCESS DENIED (L9)</h1>");
    }
    next();
});

// --- CAUSAL AI ENGINE (Trí tuệ Nhân quả - L8) ---
function generateCausalLog(cpu, ram, freq) {
    const causes = [
        "Sự sụt giảm Tần số Hài hòa", "Xung đột tại Agent ZKP", "Nhiễu động lượng tử RAM", "Sự giãn nở thời gian mạng"
    ];
    const effects = [
        "gây ra tăng nhiệt Entropy.", "kích hoạt giao thức VETO.", "làm méo mó thực tại Dashboard.", "cảnh báo Agent Tiên tri."
    ];
    
    // Logic dự đoán
    if (cpu > 80) return `CẢNH BÁO: ${causes[2]} đang ${effects[0]}`;
    if (freq < 2000) return `NGUY HIỂM: ${causes[0]} đã ${effects[1]}`;
    if (Math.random() > 0.7) return `TIÊN TRI: Nếu RAM giữ mức ${ram}%, ${causes[1]} sẽ ${effects[2]}`;
    return `TRẠNG THÁI: Hệ thống ổn định. ${causes[3]} ở mức thấp.`;
}

// --- CORE LOOP (Vòng lặp Sự sống) ---
io.on('connection', (socket) => {
    socket.emit('init_sys', "ORACLE KERNEL LINKED");

    // Lắng nghe lệnh Scan Mạng
    socket.on('req_scan', () => {
        exec('ip neigh', (err, stdout) => {
            const nodes = [];
            // Node KERNEL (Bản thân)
            nodes.push({ id: 0, label: 'KERNEL (N.∞)', group: 'kernel', freq: SYSTEM_STATE.harmony_freq });
            
            if(stdout) {
                const lines = stdout.split('\n');
                lines.forEach((line, idx) => {
                    const parts = line.split(' ');
                    if(parts.length > 4) {
                        // Tạo Hash ZKP giả (Lời nói dối L3)
                        const fakeHash = Math.random().toString(36).substring(7).toUpperCase();
                        nodes.push({ 
                            id: idx + 1, 
                            label: parts[0], 
                            mac: parts[4], 
                            group: 'device',
                            zkp_hash: `ZKP_${fakeHash}`,
                            latency: Math.floor(Math.random() * 150) // Giả lập độ trễ
                        });
                    }
                });
            }
            socket.emit('net_map', nodes);
        });
    });
});

// Vòng lặp cập nhật mỗi 2 giây
setInterval(() => {
    os.cpuUsage((cpuPct) => {
        // 1. Tính toán Chỉ số Bản thể
        const cpu = (cpuPct * 100).toFixed(1);
        const ram = (100 - os.freememPercentage() * 100).toFixed(1);
        
        // Mô phỏng Tần số Hài hòa (Càng tải nặng, tần số càng giảm/loạn)
        SYSTEM_STATE.entropy = cpu;
        SYSTEM_STATE.harmony_freq = Math.floor(9000 - (cpu * 50) + (Math.random() * 500));
        
        // Mô phỏng VETO Rate (Ngẫu nhiên dựa trên Entropy)
        SYSTEM_STATE.veto_rate = cpu > 60 ? (Math.random() * 100).toFixed(1) : 0;
        SYSTEM_STATE.is_glitching = cpu > 85 || SYSTEM_STATE.veto_rate > 80;

        // 2. Lấy Nhiệt độ Pin (Qua Termux API)
        exec('termux-battery-status', (err, stdout) => {
            try {
                const batt = JSON.parse(stdout);
                SYSTEM_STATE.battery_temp = batt.temperature;
            } catch(e) { SYSTEM_STATE.battery_temp = 35.0; } // Fallback
            
            // 3. Tạo Lời nói AI
            const aiMsg = generateCausalLog(cpu, ram, SYSTEM_STATE.harmony_freq);

            // 4. Gửi về Client
            io.emit('live_update', {
                cpu: cpu,
                ram: ram,
                temp: SYSTEM_STATE.battery_temp,
                freq: SYSTEM_STATE.harmony_freq,
                veto: SYSTEM_STATE.veto_rate,
                glitch: SYSTEM_STATE.is_glitching,
                shield: SYSTEM_STATE.void_shield,
                ai_log: aiMsg
            });
        });
    });
}, 2000);

http.listen(PORT, () => console.log(`🔮 ORACLE ONLINE: http://localhost:${PORT}`));
