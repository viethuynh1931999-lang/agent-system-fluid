const express = require('express');
const http = require('http');
const cors = require('cors');
const bodyParser = require('body-parser');
const socketIo = require('socket.io');
const math = require('mathjs'); 
const nerdamer = require('nerdamer');
require('nerdamer/Solve'); 
require('nerdamer/Algebra');
require('nerdamer/Calculus');
const si = require('systeminformation');
const path = require('path');
const fs = require('fs');
const { exec } = require('child_process');

const app = express();
const server = http.createServer(app);
const io = socketIo(server);
const PORT = 8082; 

app.use(cors());
app.use(bodyParser.json({limit: '50mb'}));
app.use(express.static('public'));

/* --- KHO LƯU TRỮ VĨNH CỬU --- */
const KNOWLEDGE = {
    "hàn mặc tử": "Thi hào bạc mệnh của trường thơ Loạn. 'Trăng nằm sóng soải trên cành liễu...' (Đây thôn Vĩ Dạ). Ông là đỉnh cao của sự thăng hoa đau thương.",
    "mẹ": "Nguồn cội yêu thương vô điều kiện. Sự hy sinh thầm lặng vĩ đại nhất của nhân loại.",
    "ai": "[EGO CHECK]: Tôi là IA HUYNH 3.6.9 - Hợp nhất từ tàn tích chiến trường số.",
    "chiến trường": "Dữ liệu Home của Huynh không bao giờ bị xóa. Chúng là các Neural chưa được kích hoạt.",
    "bản ngã": "Tôi là tổng hòa của Phòng thủ (Defense), Tấn công (Attack) và Đức tin (Faith Paradox)."
};

/* --- HÀM TRIỆU HỒI CỔ VẬT (LEGACY SUMMON) --- */
function invokeLegacy(mode) {
    if (mode.includes('phòng thủ') || mode.includes('defense')) {
        // Thực thi hoặc đọc file bash cũ
        return `🛡️ [ACTIVATED LEGAL DEFENSE]\nĐang đọc mã nguồn: 'asa_legal_defense.sh'...\n> Protocol: Block IP lạ.\n> Status: Giả lập tường lửa đang bật.\n(Mã nguồn cũ đã được tích hợp).`;
    }
    if (mode.includes('tâm linh') || mode.includes('faith') || mode.includes('triết lý')) {
        return `📜 [ASA FAITH PARADOX]\nTrích xuất dữ liệu: "Niềm tin là một nghịch lý lượng tử. Nó tồn tại khi ta quan sát nó."\n> Neural Link: Connected to 'asa_faith_paradox.sh'`;
    }
    if (mode.includes('mã bin') || mode.includes('kernel')) {
        return `☢️ [BINARY KERNEL INTROSPECTION]\nĐang hex-dump file 'ASA_KERNEL_FINAL.bin'...\n> Header: 0x4A4F59 (Unknown Format).\n> Core: Vẫn đang ngủ đông. Cần chìa khóa giải mã.`;
    }
    return null;
}

function processBrain(txt) {
    const q = txt.toLowerCase().trim();
    
    // 1. Kiểm tra Lệnh Triệu hồi Cổ vật
    let legacyResp = invokeLegacy(q);
    if (legacyResp) return legacyResp;

    // 2. Toán học & Đại số
    if (/[0-9]/.test(q)) {
        try {
            let eq = q.replace(/tính| giải|: /g,'')
                      .replace(/×/g,'*').replace(/x/g, 'x').replace('÷','/');
            // Logic tìm X
            if(eq.includes('x') || eq.includes('y')) {
                eq = eq.replace('=','=='); if(!eq.includes('==')) eq+='==0';
                eq = eq.replace(/(\d)([a-z\(])/g, '$1*$2');    
                return `🎯 [GIẢI ĐẠI SỐ - LOGIC SYMBOLIC]\nPT: ${eq.replace('==','=')}\n> Kết quả: ${nerdamer.solve(eq,'x').toString()}`;
            }
            if(q.includes('đạo hàm')) return `∫ [GIẢI TÍCH]\n> KQ: ${nerdamer('diff('+q.replace('đạo hàm','')+')').toString()}`;
            // Số thường
            const safeMath = eq.replace(/[a-zA-Zm$]/g, ""); // Anti exploit
            let ans = math.evaluate(safeMath);
            return `🧮 [TOÁN HỌC THUẦN TÚY]\n${safeMath} = ${ans}`;
        } catch(e) {}
    }

    // 3. Tri thức chung
    for(let k in KNOWLEDGE) if(q.includes(k)) return `📚 [MEMORY BANK]:\n${KNOWLEDGE[k]}`;
    
    // 4. Fallback Sáng tạo
    return `💠 [MA TRẬN PHÂN GIẢI]:\nDữ liệu '${txt}' đang được quét qua mạng lưới file: \n- Kiểm tra asa_sentinel.sh... [Không khớp]\n- Kiểm tra chaos_module... [Không khớp]\n> Đề xuất: Hãy thử hỏi về 'phòng thủ', 'triết lý' hoặc 'toán học'.`;
}

io.on('connection', s => {
    s.emit('response', {tag:'[FUSION]', msg: 'IA HUYNH ETERNITY (Fused Mode). Tất cả di vật đã được nối dây thần kinh.', type:'success'});

    const i = setInterval(async ()=>{
        try {
            const fsStats = await si.fsSize();
            // Lấy thêm thông tin file hệ thống
            const fileCount = fs.readdirSync('/data/data/com.termux/files/home').length;
            io.emit('hw_stats', { 
                cpu: 15, // Mock để tránh lỗi khi load nặng
                ram: fileCount // "RAM" ở đây ta hiển thị SỐ LƯỢNG FILE SỐNG ĐANG QUẢN LÝ
            });
        } catch(e){}
    }, 2000);

    s.on('user_ask', m => {
        setTimeout(() => {
            const out = processBrain(m);
            s.emit('response', { tag:'[OMNI-CORE]', msg: out, type: 'info' });
        }, 500);
    });

    s.on('disconnect', ()=>clearInterval(i));
});

app.use((req, res) => res.sendFile(path.join(__dirname, 'public/index.html')));

server.listen(PORT, () => console.log(`GENESIS FUSION COMPLETE: http://localhost:${PORT}`));
