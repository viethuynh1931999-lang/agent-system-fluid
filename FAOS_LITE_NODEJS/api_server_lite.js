const express = require('express');
const { createClient } = require('redis');
const path = require('path');
const app = express();
const port = 8082;

// --- CẤU HÌNH HỆ THỐNG ---
const AGENTS = ["AgentA", "AgentB", "AgentC", "AgentD_VIP"];
const MASTER_API_KEY = "AGENT_MASTER_KEY_DEMO";
const ADMIN_NAME = "Nguyễn Việt Huỳnh";

const UNLOCKED_LAYERS = {
    "T7 (Tree Analyzer)": "Khả năng Tự nhận thức về Cấu trúc File",
    "T9 (Logic Core)": "Khả năng Xử lý Thuật toán và Logic"
};
const LOCKED_LAYERS = {
    "T1 (Security Gate)": "Kiểm soát truy cập (LOCKED IP CORE)",
    "T6 (Log Analyzer)": "Phân tích Lỗi (LOCKED IP CORE)"
};

// --- KẾT NỐI REDIS ---
// Dùng cú pháp mới của redis v4
const redisClient = createClient();
redisClient.on('error', (err) => console.error('Redis Client Error', err));

(async () => {
    try {
        await redisClient.connect();
        console.log('✅ Đã kết nối Redis thành công.');
    } catch (err) {
        console.error('Không thể kết nối Redis. Health check sẽ ở chế độ giả lập.', err);
    }
})();

// Middleware
const checkApiKey = (req, res, next) => {
    const apiKey = req.headers['x-api-key'];
    if (apiKey === MASTER_API_KEY) next();
    else res.status(401).json({ status: "ERROR", message: "API Key không hợp lệ." });
};

app.use(express.static(path.join(__dirname, 'public')));

// API Endpoint Health Check
app.get('/api/health', checkApiKey, async (req, res) => {
    let healthData = [];
    try {
        if (!redisClient.isReady) {
            // Chế độ giả lập nếu Redis lỗi
            AGENTS.forEach(agentId => {
                healthData.push({ Agent: agentId, Status: agentId === "AgentB" ? "CRITICAL" : "ONLINE (SIMULATED)" });
            });
        } else {
            // Chế độ thật
            for (const agentId of AGENTS) {
                let status = await redisClient.get(`health:${agentId}`);
                if (!status) status = agentId === "AgentB" ? "CRITICAL" : "ONLINE";
                healthData.push({ Agent: agentId, Status: status });
            }
        }
        res.json({ status: "SUCCESS", data: healthData });
    } catch (error) {
        res.status(500).json({ status: "ERROR", message: "Lỗi nội bộ: " + error.message });
    }
});

// Trang Dashboard HTML
app.get('/', (req, res) => {
    res.send(`
        <!DOCTYPE html>
        <html lang="vi">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>FAOS LITE Dashboard</title>
            <style>
                body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background-color: #121212; color: #e0e0e0; padding: 15px; }
                .container { max-width: 800px; margin: auto; background: #1e1e1e; padding: 25px; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.5); border-top: 3px solid #00c853; }
                h1, h2 { color: #69f0ae; }
                .agent-status { display: inline-block; padding: 8px 12px; margin: 4px; border-radius: 20px; font-weight: bold; font-size: 0.9em; box-shadow: 0 2px 5px rgba(0,0,0,0.3); }
                .ONLINE { background-color: #2e7d32; color: white; }
                .CRITICAL { background-color: #c62828; color: white; }
                .panel { padding: 15px; margin-top: 15px; border-radius: 5px; border-left: 3px solid; }
                .LOCK { background-color: #3e2723; border-color: #ff9800; }
                .unlocked { background-color: #1a237e; border-color: #3f51b5; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Fluid-Agent OS (FAOS) - LITE</h1>
                <p>Bản quyền: ${ADMIN_NAME} | Trạng thái: Giới hạn (Node.js/Redis)</p>
                <h2>1. Mạng lưới Agent (P2P Health)</h2>
                <div id="health-status">Đang tải...</div>
                <h2>2. Tầng Logic đã Mở khóa</h2>
                ${Object.entries(UNLOCKED_LAYERS).map(([layer, desc]) => `<div class="panel unlocked"><strong>✅ ${layer}:</strong> ${desc}</div>`).join('')}
                <h2>3. Tầng Logic bị KHÓA</h2>
                ${Object.entries(LOCKED_LAYERS).map(([layer, desc]) => `<div class="panel LOCK"><strong>🔒 ${layer}:</strong> ${desc}</div>`).join('')}
            </div>
            <script>
                function fetchHealth() {
                    fetch('/api/health', { headers: { 'X-API-KEY': '${MASTER_API_KEY}' } })
                    .then(res => res.json()).then(data => {
                        const div = document.getElementById('health-status');
                        if (data.status === 'SUCCESS') {
                            div.innerHTML = data.data.map(a => \`<span class="agent-status \${a.Status.split(' ')[0]}">\${a.Agent}: \${a.Status}</span>\`).join('');
                        } else {
                            div.innerHTML = \`<span class="agent-status CRITICAL">\${data.message}</span>\`;
                        }
                    }).catch(err => {
                        document.getElementById('health-status').innerHTML = '<span class="agent-status CRITICAL">Lỗi kết nối Server!</span>';
                    });
                }
                fetchHealth();
                setInterval(fetchHealth, 5000); // Làm mới mỗi 5 giây
            </script>
        </body>
        </html>
    `);
});

app.listen(port, () => console.log(`Server đang chạy tại http://localhost:${port}`));
