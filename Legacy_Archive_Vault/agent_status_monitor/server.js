const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const os = require('os');
const { exec } = require('child_process');

const PORT = 8082;
app.use(express.static('public'));

// --- HÀM LẤY CPU LOAD (Do Node.js không có hàm trực tiếp lấy %) ---
function getCPUInfo() {
    const cpus = os.cpus();
    let user = 0, nice = 0, sys = 0, idle = 0, irq = 0;
    for (let cpu of cpus) {
        user += cpu.times.user; nice += cpu.times.nice;
        sys += cpu.times.sys; idle += cpu.times.idle; irq += cpu.times.irq;
    }
    return { idle, total: user + nice + sys + idle + irq };
}

let startStats = getCPUInfo();

// --- VÒNG LẶP REAL-TIME (1 giây/lần) ---
setInterval(() => {
    // 1. Tính toán CPU %
    const endStats = getCPUInfo();
    const idleDiff = endStats.idle - startStats.idle;
    const totalDiff = endStats.total - startStats.total;
    const cpuPct = 100 - Math.floor(100 * idleDiff / totalDiff);
    startStats = endStats;

    // 2. Tính toán RAM %
    const totalMem = os.totalmem();
    const freeMem = os.freemem();
    const ramPct = Math.floor(((totalMem - freeMem) / totalMem) * 100);

    // 3. Lấy thông tin PIN (Qua Termux API)
    exec('termux-battery-status', (err, stdout) => {
        let battery = { percentage: 100, temperature: 0, status: 'UNKNOWN' };
        
        // Nếu có Termux API, parse JSON
        if (!err && stdout) {
            try {
                const data = JSON.parse(stdout);
                battery = data;
            } catch (e) {}
        } 
        // Nếu không (hoặc lỗi), giả lập dữ liệu để UI không bị trống
        else {
             battery.percentage = 85; 
             battery.temperature = 37.5;
             battery.status = 'PLUGGED (SIMULATED)';
        }

        // 4. BẮN DỮ LIỆU VỀ FRONTEND
        io.emit('status_update', {
            cpu: cpuPct || 0,
            ram: ramPct,
            bat_lvl: battery.percentage,
            bat_temp: battery.temperature,
            bat_stat: battery.status
        });
    });

}, 1000); // Cập nhật mỗi 1000ms (1s)

http.listen(PORT, () => console.log(`[MONITOR ONLINE] http://localhost:${PORT}`));
