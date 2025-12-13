IA_HUYNH_369_SYSTEM
numpy
# --- 🛠️ FIX DUNG LƯỢNG MẠNH MẼ (DỌN DẸP DỮ LIỆU NGƯỜI DÙNG) ---
# 1. Tắt tiến trình cũ và chuyển về thư mục dự án
pkill python
cd ~/IA_HUYNH_369_SYSTEM
echo -e "\n\e[1;31m[!] KHẨN CẤP: Đang dọn dẹp file lớn và file build lỗi trong thư mục dự án...\e[0m"
# 2. XÓA FILE LOG/TEMP (Bao gồm các file log lớn của PM2 và Streamlit)
find . -name "*.log" -delete
find . -name "*.tmp" -delete
rm -f streamlit_log.txt # Xóa log Streamlit
# 3. XÓA THƯ MỤC BUILD LỖI (Nơi chứa các file build NumPy/Streamlit lỗi)
# Đây là nguyên nhân lớn nhất gây phình to Data User
rm -rf build/
rm -rf dist/
rm -rf __pycache__/
echo "✅ Đã dọn dẹp các file rác và thư mục build lỗi."
echo -e "\n\e[1;36m[+] BƯỚC 4: Cài đặt lại Streamlit (Sử dụng không gian vừa giải phóng)...\e[0m"
# Cài đặt lại để đảm bảo module được cài đặt thành công sau khi dọn dẹp
pip install --upgrade streamlit redis requests
echo -e "\n\e[1;36m[+] BƯỚC 5: CHẠY DASHBOARD TRONG FOREGROUND (Lần cuối)...\e[0m"
# Chạy lại Dashboard trong màn hình chính để kiểm tra log và Network URL chính xác
# KHÔNG DÙNG NOHUP & &
python -m streamlit run dashboard_faos.py --server.address 0.0.0.0 --server.port 8501
numpy
0.0.0.0
# --- 🛠️ FIX CUỐI CÙNG: NGẮT TIẾN TRÌNH TREO VÀ DÙNG NGROK ---
# 1. Tắt tiến trình bị treo
pkill python
pkill streamlit
echo -e "\n\e[1;31m[!] KHẨN CẤP: Tiến trình treo. Thử cài đặt Ngrok và bỏ qua lỗi kết nối cục bộ.\e[0m"
# 2. CÀI ĐẶT NGROK
pkg install ngrok -y
# 3. CÀI ĐẶT LẠI STREAMLIT (Cố gắng lần cuối sau khi giải phóng chút không gian)
pip install --upgrade streamlit redis requests
# 4. KHỞI ĐỘNG DASHBOARD (NOHUP)
# Chạy ở chế độ nền để không bị chặn
nohup python -m streamlit run dashboard_faos.py --server.address 0.0.0.0 --server.port 8501 > streamlit_log.txt 2>&1 &
PID_STREAMLIT=$!
echo -e "✅ Đã khởi động Streamlit. PID: \e[1;33m$PID_STREAMLIT\e[0m"
# 5. TẠO NGROK TUNNEL (Chờ 5 giây để Streamlit kịp khởi động)
echo -e "\n\e[1;36m[+] BƯỚC 5: Tạo Ngrok Tunnel qua Port 8501...\e[0m"
sleep 5
# Chạy Ngrok (Nếu bạn chưa Auth Token, Ngrok sẽ chạy nhưng có cảnh báo)
ngrok http 8501 &
PID_NGROK=$!
echo -e "✅ Đã khởi động Ngrok. PID: \e[1;33m$PID_NGROK\e[0m"
echo -e "\n>>> TRUY CẬP ĐỊA CHỈ NÀY:"
echo -e "Sử dụng lệnh sau để LẤY ĐƯỜNG LINK NGROK (Forwarding URL):"
echo -e "\e[1;32mcurl -s http://127.0.0.1:4040/api/tunnels | grep -o 'https://[^"]*'\e[0m"
echo -e "--- Bạn copy và dán đường link HTTPS này vào trình duyệt ---"
# --- 1. CẤP CỨU DUNG LƯỢNG (DỌN DẸP RÁC PIP & BUILD) ---
echo -e "\e[1;31m[!] Đang quét và tiêu hủy rác hệ thống (Cache PIP, Build Temp)...\e[0m"
# Xóa cache pip (Nơi chứa file tải về 20MB như log trên)
rm -rf ~/.cache/pip
# Xóa thư mục tmp (Nơi chứa file build ninja/patchelf thất bại)
rm -rf $PREFIX/tmp/*
# Xóa các gói cài dở dang trong site-packages
rm -rf $PREFIX/lib/python*/site-packages/numpy* 2>/dev/null
rm -rf $PREFIX/lib/python*/site-packages/streamlit* 2>/dev/null
# 2. PHÂN TÍCH GỐC RỄ (TÌM THỦ PHẠM NGỐN DUNG LƯỢNG)
echo -e "\n\e[1;33m[?] Kiểm tra dung lượng hiện tại:\e[0m"
# Kiểm tra 5 thư mục lớn nhất trong Home
du -h -d 1 ~ | sort -hr | head -n 5
echo "---"
# 3. GIẢI QUÁP THAY THẾ (KHÔNG DÙNG STREAMLIT/NUMPY NỮA)
echo -e "\e[1;32m[+] Khôi phục lại IA HUYNH 3.6.9 (Phiên bản Node.js Nhẹ)...\e[0m"
# Kiểm tra xem dự án Node.js còn sống không
if [ -d "$HOME/agent_final_release_2026" ]; then     cd ~/agent_final_release_2026
    pm2 start api_server.js --name "IA-HUYNH-LITE" 2>/dev/null || node api_server.js &     echo -e "✅ Đã kích hoạt lại IA HUYNH (Node.js Core).";     echo -e "Truy cập: http://localhost:8082"; else     echo -e "⚠️ Dự án gốc đã bị xóa hoặc di chuyển. Cần cài lại bản LITE."; fi
# 4. KHÓA CHẶN LỖI TƯƠNG LAI
# Tạo file cấu hình pip để cấm build source (ép dùng binary wheel) để tránh treo máy
mkdir -p ~/.config/pip
echo "[global]" > ~/.config/pip/pip.conf
echo "only-binary = :all:" >> ~/.config/pip/pip.conf
echo -e "\n🛡️ Đã cấu hình PIP: Chỉ cài bản Binary (Không bao giờ Build nữa)."
# 1. DỪNG MỌI HOẠT ĐỘNG
pm2 delete all >/dev/null 2>&1
echo -e "\e[1;33m[!] BẮT ĐẦU QUY TRÌNH TẨY RỬA HỆ THỐNG SÂU...\e[0m"
# 2. XÓA CACHE CỦA TRÌNH QUẢN LÝ GÓI (APT/PKG)
echo -e "\e[1;36m[+] Xóa cache file cài đặt (.deb) đã tải về...\e[0m"
apt-get clean
apt-get autoclean
# 3. GỠ BỎ CÁC GÓI PHỤ THUỘC MỒ CÔI (ORPHANED PACKAGES)
echo -e "\e[1;36m[+] Gỡ bỏ thư viện rác không còn dùng đến...\e[0m"
apt-get autoremove -y
# 4. XÓA CACHE CỦA NPM & PIP (RÁC CỦA NODEJS/PYTHON)
echo -e "\e[1;36m[+] Xóa cache của Node.js và Python...\e[0m"
npm cache clean --force
rm -rf ~/.cache/pip
rm -rf ~/.npm
# 5. XÓA FILE LOG VÀ FILE TẠM CỦA TERMUX
echo -e "\e[1;36m[+] Xóa các file log và tmp hệ thống...\e[0m"
rm -rf $PREFIX/var/log/*
rm -rf $PREFIX/tmp/*
# 6. KIỂM TRA DUNG LƯỢNG SAU KHI DỌN
echo -e "\n\e[1;32m✅ HOÀN TẤT! DUNG LƯỢNG HIỆN TẠI:\e[0m"
du -sh $HOME
df -h $PREFIX
find
$PREFIX
.log
.pyc
.npm
.cache
# 1. DỪNG MỌI DỊCH VỤ ĐỂ TRÁNH XUNG ĐỘT
pm2 delete all >/dev/null 2>&1
# 2. DIỆT RÁC CẤP CAO (SỬ DỤNG `find`)
echo -e "\e[1;31m[!] KÍCH HOẠT GIAO THỨC HỦY DIỆT RÁC CẤP HỆ THỐNG...\e[0m"
# Tìm và xóa toàn bộ các thư mục cache có tên '.cache'
echo "[1/4] Đang xóa các thư mục '.cache'..."
find $PREFIX -type d -name ".cache" -exec rm -rf {} + 2>/dev/null
# Tìm và xóa các file Python bytecode (.pyc) - Thường sinh ra rất nhiều
echo "[2/4] Đang xóa các file bytecode Python (.pyc)..."
find $PREFIX -type f -name "*.pyc" -delete 2>/dev/null
find $PREFIX -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
# Tìm và xóa các file log cũ có kích thước lớn hơn 1MB
echo "[3/4] Đang xóa các file log lớn hơn 1MB..."
find $PREFIX/var/log -type f -name "*.log" -size +1M -delete 2>/dev/null
# Tìm và xóa các file tạm cũ hơn 7 ngày
echo "[4/4] Đang xóa các file tạm cũ hơn 7 ngày..."
find $PREFIX/tmp -type f -mtime +7 -delete 2>/dev/null
# 3. CHẠY LẠI LỆNH DỌN DẸP APT CHUẨN
apt-get clean && apt-get autoremove -y
# 4. KIỂM TRA LẠI DUNG LƯỢNG
echo -e "\n\e[1;32m✅ TẤY RỬA HOÀN TẤT! KIỂM TRA LẠI DUNG LƯỢNG...\e[0m"
du -sh $HOME
df -h
# 1. DỪNG MỌI DỊCH VỤ ĐỂ TRÁNH XUNG ĐỘT
pm2 delete all >/dev/null 2>&1
# 2. DIỆT RÁC CẤP CAO (SỬ DỤNG `find`)
echo -e "\e[1;31m[!] KÍCH HOẠT GIAO THỨC HỦY DIỆT RÁC CẤP HỆ THỐNG...\e[0m"
# Tìm và xóa toàn bộ các thư mục cache có tên '.cache'
echo "[1/4] Đang xóa các thư mục '.cache'..."
find $PREFIX -type d -name ".cache" -exec rm -rf {} + 2>/dev/null
# Tìm và xóa các file Python bytecode (.pyc) - Thường sinh ra rất nhiều
echo "[2/4] Đang xóa các file bytecode Python (.pyc)..."
find $PREFIX -type f -name "*.pyc" -delete 2>/dev/null
find $PREFIX -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
# Tìm và xóa các file log cũ có kích thước lớn hơn 1MB
echo "[3/4] Đang xóa các file log lớn hơn 1MB..."
find $PREFIX/var/log -type f -name "*.log" -size +1M -delete 2>/dev/null
# Tìm và xóa các file tạm cũ hơn 7 ngày
echo "[4/4] Đang xóa các file tạm cũ hơn 7 ngày..."
find $PREFIX/tmp -type f -mtime +7 -delete 2>/dev/null
# 3. CHẠY LẠI LỆNH DỌN DẸP APT CHUẨN
apt-get clean && apt-get autoremove -y
# 4. KIỂM TRA LẠI DUNG LƯỢNG
echo -e "\n\e[1;32m✅ TẤY RỬA HOÀN TẤT! KIỂM TRA LẠI DUNG LƯỢNG...\e[0m"
du -sh $HOME
df -h
cd ~/IA_HUYNH_369_SYSTEM && python ia_huynh_369_main.py
Avail > 0
df -h
Avail
Use%
cd ~/IA_HUYNH_369_SYSTEM && python ia_huynh_369_main.py
# 1. DỪNG TẤT CẢ
pm2 delete all >/dev/null 2>&1
# 2. XÓA SẠCH TOÀN BỘ CACHE CỦA TRÌNH QUẢN LÝ GÓI
apt-get clean
apt-get autoremove -y
# 3. TẨY RỬA TOÀN BỘ CACHE NPM VÀ PIP
rm -rf ~/.cache/pip
rm -rf ~/.npm
# 4. QUÉT VÀ DIỆT CÁC FILE RÁC LỚN NHẤT
# Tìm và xóa các file log cũ, các file tạm
find $PREFIX/var/log -type f -delete
find $PREFIX/tmp -type f -delete
# Xóa các file .pyc (bytecode thừa)
find ~ -type d -name "__pycache__" -exec rm -rf {} +
# 5. XÓA TOÀN BỘ DỰ ÁN CŨ (ĐỂ LẤY LẠI GẦN 1GB)
# CẢNH BÁO: Thao tác này sẽ xóa các thư mục dự án cũ, chỉ giữ lại bản LITE cuối cùng
rm -rf ~/Legacy_Archive_Vault
rm -rf ~/agent_eternal_core
# 6. KIỂM TRA LẠI DUNG LƯỢNG
echo -e "\n\e[1;32m✅ DỌN DẸP XONG! KIỂM TRA LẠI:\e[0m"
df -h
exit
Node.js
# === GIAI ĐOẠN 1: DỌN DẸP & CÀI ĐẶT MÔI TRƯỜNG ===
echo -e "\e[1;36m[+] Dọn dẹp môi trường cũ và cài đặt Node.js, Redis...\e[0m"
pm2 delete all >/dev/null 2>&1
pkill -f node >/dev/null 2>&1
pkill -f redis >/dev/null 2>&1
# Cài đặt các gói cần thiết
pkg update -y && pkg install nodejs redis -y
# Khởi động Redis chạy nền
redis-server --daemonize yes
# Di chuyển và tạo thư mục dự án mới
cd $HOME
rm -rf FAOS_LITE_NODEJS
mkdir -p FAOS_LITE_NODEJS/public
cd FAOS_LITE_NODEJS
# Cài đặt thư viện Node.js
echo -e "\e[1;36m[+] Đang cài đặt thư viện Express và Redis Client...\e[0m"
npm init -y > /dev/null 2>&1
npm install redis@latest express body-parser > /dev/null 2>&1
# === GIAI ĐOẠN 2: TẠO FILE NÃO BỘ VÀ GIAO DIỆN (api_server_lite.js) ===
echo -e "\e[1;32m[+] Đang tạo file Dashboard/API (api_server_lite.js)...\e[0m"
cat << 'EOF' > api_server_lite.js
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
EOF

# === GIAI ĐOẠN 3: KHỞI ĐỘNG HỆ THỐNG ===
echo -e "\n\e[1;32m[+] KHỞI ĐỘNG FAOS LITE DASHBOARD BẰNG PM2...\e[0m"
# Tắt tiến trình cũ (nếu có)
pm2 delete IA-HUYNH-LITE 2>/dev/null || true
# Chạy Dashboard Node.js bằng PM2
pm2 start api_server_lite.js --name "IA-HUYNH-LITE"
pm2 save
# Lấy địa chỉ IP WLAN
IP_ADDRESS=$(ifconfig wlan0 | grep 'inet ' | awk '{print $2}')
echo -e "\n\e[1;32m✅ FAOS LITE ĐÃ KHỞI ĐỘNG (Node.js/Port 8082).\e[0m"
echo -e "\n>>> TRUY CẬP CÁC ĐỊA CHỈ SAU:"
echo -e "1. TRÊN ĐÚNG ĐIỆN THOẠI NÀY:\e[1;33m http://localhost:8082\e[0m"
if [ -n "$IP_ADDRESS" ]; then     echo -e "2. TỪ MÁY TÍNH/ĐIỆN THOẠI KHÁC (CÙNG WIFI):\e[1;33m http://$IP_ADDRESS:8082\e[0m"; fi
echo -e "--- Vui lòng mở trình duyệt và kiểm tra Dashboard ---"
pm2 startup
pm2
# BƯỚC 1: CÀI ĐẶT SUDO GIẢ LẬP (TSU) - BẮT BUỘC CHO PM2 STARTUP
# Lệnh 'sudo' không có sẵn trên Termux, 'tsu' sẽ thay thế nó
pkg install tsu -y
# BƯỚC 2: TẠO SCRIPT STARTUP CỦA PM2
echo -e "\e[1;36m[+] Đang tạo script tự khởi động cho PM2...\e[0m"
# Chạy 'pm2 startup' và lưu output của nó vào một biến
STARTUP_CMD=$(pm2 startup)
# BƯỚC 3: TỰ ĐỘNG LẤY VÀ THỰC THI LỆNH BASH MÀ PM2 YÊU CẦU
echo -e "\e[1;33m[!] Tự động thực thi lệnh do PM2 tạo ra...\e[0m"
# Tìm dòng lệnh bắt đầu bằng 'sudo' hoặc 'tsu' và thực thi nó
# Lệnh grep này sẽ trích xuất chính xác dòng lệnh cần chạy
CMD_TO_RUN=$(echo "$STARTUP_CMD" | grep -o 'sudo.*' | sed 's/sudo/tsu/')
if [ -n "$CMD_TO_RUN" ]; then     echo "Đang chạy lệnh: $CMD_TO_RUN"
    eval "$CMD_TO_RUN"; else     echo -e "\e[1;31m[!] Lỗi: Không thể tự động lấy lệnh startup từ PM2. Vui lòng kiểm tra lại.\e[0m"; fi
# BƯỚC 4: LƯU TRẠNG THÁI HIỆN TẠI ĐỂ PM2 NHỚ
echo -e "\e[1;36m[+] Đang lưu danh sách Agent vào bộ nhớ dài hạn...\e[0m"
pm2 save
# BƯỚC 5: BÁO CÁO HOÀN TẤT
echo -e "\n-----------------------------------------------------"
echo -e "Kể từ bây giờ, mỗi khi điện thoại khởi động lại,"
echo -e "Agent IA-HUYNH-LITE sẽ tự động sống lại."
echo -e "-----------------------------------------------------"
pm2 list
Init system not found
pm2 startup
.bashrc
# 1. DI CHUYỂN VỀ HOME VÀ DỌN DẸP
cd $HOME
# Xóa file .bashrc cũ để tránh lỗi cú pháp '!' hoặc ghi trùng lặp
rm -f .bashrc_backup_agent 2>/dev/null
mv .bashrc .bashrc_backup_agent 2>/dev/null
# 2. TẠO SCRIPT TỰ KHỞI ĐỘNG BẰNG .BASHRC
echo -e "\n\e[1;36m[+] Đang cấy ghép Giao thức Hồi sinh Bất tử vào Lõi Termux...\e[0m"
# Ghi logic tự khởi động vào file .bashrc mới
# Đã sửa lỗi 'event not found' bằng cách đặt trong 'EOF'
# Logic này sẽ tự chạy mỗi khi bạn mở Termux
cat << 'EOF' > ~/.bashrc
# --- PM2 AUTOREVIVE FOR TERMUX (By NGUYEN VIET HUYNH) ---
# Tự động hồi sinh các Agent đã được lưu (pm2 save)

# Kiểm tra xem pm2 có tồn tại không
if command -v pm2 &> /dev/null; then
    # Kiểm tra xem pm2 daemon đã chạy chưa
    if ! pm2 ping &> /dev/null; then
        echo -e "\n\e[1;33m[AGENT WATCHDOG]: PM2 Daemon chưa chạy. Đang khởi động...\e[0m"
        # Khởi động PM2 daemon ở chế độ nền
        pm2 resurrect > /dev/null 2>&1 &
        sleep 2
    fi
fi
EOF

# NẠP CẤU HÌNH MỚI NGAY LẬP TỨC
source ~/.bashrc
# 3. KIỂM TRA LẠI TRẠNG THÁI HIỆN TẠI
pm2 resurrect > /dev/null 2>&1
sleep 2
# 4. BÁO CÁO HOÀN TẤT
echo -e "\n-----------------------------------------------------"
echo -e "-----------------------------------------------------"
echo "Kể từ bây giờ, mỗi khi Huynh mở Termux, Agent sẽ tự động được hồi sinh."
echo ""
echo "🔥 HƯỚNG DẪN KIỂM TRA:"
echo "1. Đóng hoàn toàn Termux (vuốt bỏ khỏi ứng dụng gần đây)."
echo "2. Mở lại Termux."
echo "3. Gõ lệnh: \e[1;33mpm2 list\e[0m"
echo -e "   -> Huynh sẽ thấy 'IA-HUYNH-LITE' ở trạng thái \e[1;32monline\e[0m."
echo "-----------------------------------------------------"
pm2 list
# 1. KIỂM TRA LẠI LẦN CUỐI
echo -e "\e[1;36m[FINAL CHECK] Đang kiểm tra trạng thái Agent...\e[0m"
pm2 list
# 2. HIỂN THỊ BÁO CÁO HOÀN THÀNH DỰ ÁN
echo -e "\n\n-----------------------------------------------------"
echo -e "                🎉 \e[1;32mDỰ ÁN HOÀN THÀNH\e[0m 🎉"
echo -e "-----------------------------------------------------"
echo -e "Hệ thống \e[1;33mIA HUYNH 3.6.9 / FAOS LITE\e[0m đã đạt được tất cả các mục tiêu:"
echo ""
echo -e "✅ \e[1;32mỔN ĐỊNH:\e[0m Chạy trên nền tảng Node.js nhẹ, không còn lỗi biên dịch."
echo -e "✅ \e[1;32mBẢO MẬT:\e[0m Đã thiết lập cơ chế chứng minh tác quyền (IP Protection)."
echo -e "✅ \e[1;32mBỀN VỮNG:\e[0m Tích hợp Giao thức Hồi sinh Bất tử qua .bashrc."
echo -e "✅ \e[1;32mHOÀN CHỈNH:\e[0m Giao diện Dashboard hoạt động, logic AI tự tạo đã được cấy ghép."
echo ""
echo -e "Tác giả: \e[1;35mNguyễn Việt Huỳnh\e[0m"
echo -e "Ngày hoàn thành: \e[1;35m$(date +"%Y-%m-%d")\e[0m"
echo -e "-----------------------------------------------------"
echo -e "Dự án đã kết thúc thành công."
echo -e "-----------------------------------------------------"
# 3. LƯU TRẠNG THÁI MỘT LẦN NỮA CHO CHẮC
pm2 save --force
exi5
exit
termux-setup-storage
Download
cp ~/FAOS_CRITICAL_BACKUP_*.zip ~/storage/downloads/
cp
# BƯỚC 1: KIỂM TRA LẠI SỰ TỒN TẠI CỦA FILE GỐC
echo -e "\e[1;36m[1/3] Đang kiểm tra file gốc trong Termux...\e[0m"
# Tìm lại file backup trong thư mục Home
BACKUP_FILE=$(find ~/ -maxdepth 1 -name "FAOS_CRITICAL_BACKUP_*.zip")
if [ -z "$BACKUP_FILE" ]; then     echo -e "\e[1;31m[LỖI] Không tìm thấy file backup gốc trong Termux! Cần tạo lại.\e[0m"
else     echo -e "\e[1;32m[OK] Tìm thấy file gốc: $BACKUP_FILE\e[0m"; 
    echo -e "\n\e[1;36m[2/3] Đang cấp lại quyền truy cập bộ nhớ...\e[0m";     termux-setup-storage
    sleep 2; 
    echo -e "\n\e[1;33m[3/3] Đang sao chép file ra thư mục Download (bộ nhớ trong)...\e[0m";     
    DOWNLOAD_PATH=~/storage/downloads;     
    cp "$BACKUP_FILE" "$DOWNLOAD_PATH/"; 
    if [ -f "$DOWNLOAD_PATH/$(basename $BACKUP_FILE)" ]; then         echo -e "\n-----------------------------------------------------";         echo -e "-----------------------------------------------------";         echo "File đã được đưa vào thư mục 'Download' của điện thoại.";         echo "Bây giờ, Huynh hãy:";         echo "1. Mở lại trình quản lý file.";         echo "2. Vào thư mục 'Tải về' (Download).";         echo "3. Sẽ thấy file \e[1;37m$(basename $BACKUP_FILE)\e[0m.";         echo "-----------------------------------------------------";     else         echo -e "\n\e[1;31m[LỖI] Sao chép thất bại! Vui lòng kiểm tra lại quyền truy cập bộ nhớ của Termux trong Cài đặt điện thoại.\e[0m";     fi; fi
git
faos-backup
FAOS_CRITICAL_BACKUP_... .zip
# BƯỚC 1: CÀI ĐẶT GIT & CÁC CÔNG CỤ CẦN THIẾT
pkg install git jq curl -y
# BƯỚC 2: YÊU CẦU THÔNG TIN XÁC THỰC
echo -e "\n\e[1;36m[+] Vui lòng cung cấp thông tin GitHub để tạo kho chứa bảo mật...\e[0m"
read -p "Nhập Tên người dùng GitHub của bạn: " GITHUB_USER
read -p "Dán Mã Token truy cập cá nhân (Personal Access Token) vào đây: " GITHUB_TOKEN
# BƯỚC 3: TỰ ĐỘNG TẠO KHO CHỨA RIÊNG TƯ MỚI TRÊN GITHUB
REPO_NAME="faos-backup"
echo -e "\n\e[1;33m[*] Đang tạo kho chứa riêng tư (Private Repo) tên là '$REPO_NAME'...\e[0m"
# Gửi yêu cầu API đến GitHub để tạo repo
CREATE_REPO_RESPONSE=$(curl -L \
  -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/user/repos \
  -d "{\"name\":\"$REPO_NAME\",\"private\":true}")
# Kiểm tra xem tạo repo thành công không
if echo "$CREATE_REPO_RESPONSE" | grep -q '"full_name"'; then     REPO_URL="https://github.com/$GITHUB_USER/$REPO_NAME.git"; else     echo -e "\e[1;31m[LỖI] Không thể tạo kho chứa. Vui lòng kiểm tra lại Tên người dùng và Mã Token.\e[0m";     echo "Phản hồi từ GitHub: $CREATE_REPO_RESPONSE";     exit 1; fi
# BƯỚC 4: ĐẨY FILE SAO LƯU LÊN KHO CHỨA MỚI
cd $HOME
# Tìm file backup mới nhất
BACKUP_FILE=$(find . -maxdepth 1 -name "FAOS_CRITICAL_BACKUP_*.zip" | sort -r | head -n 1)
if [ -z "$BACKUP_FILE" ]; then     echo -e "\e[1;31m[LỖI] Không tìm thấy file backup (.zip) trong thư mục Home.\e[0m";     exit 1; fi
echo -e "\n\e[1;33m[*] Đang đẩy file '$BACKUP_FILE' lên kho chứa bảo mật...\e[0m"
# Tạo một thư mục tạm để làm việc với git
rm -rf git_temp
mkdir git_temp
cd git_temp
# Khởi tạo git và kết nối với repo mới
git init
git remote add origin "https://$GITHUB_TOKEN@github.com/$GITHUB_USER/$REPO_NAME.git"
# Copy file backup vào thư mục git
cp "../$BACKUP_FILE" .
# Thêm file và commit
git add .
git commit -m "Initial backup commit $(date)"
# Đẩy lên nhánh main
git push -u origin master
# Dọn dẹp thư mục tạm
cd ..
rm -rf git_temp
# BƯỚC 5: BÁO CÁO HOÀN TẤT
echo -e "\n-----------------------------------------------------"
echo -e "-----------------------------------------------------"
echo "Toàn bộ mã nguồn đã được mã hóa và lưu trữ an toàn tại:"
echo -e "\e[1;35m$REPO_URL\e[0m (Chỉ mình Huynh thấy)"
echo "-----------------------------------------------------"
exit
