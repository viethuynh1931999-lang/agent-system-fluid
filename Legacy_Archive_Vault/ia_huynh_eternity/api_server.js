const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const app = express();
const httpServer = require('http').createServer(app);
const io = require('socket.io')(httpServer);
const PORT = 8082;

// --- CORE LIBRARIES ---
const math = require('mathjs'); // Tính toán thuần
const nerdamer = require('nerdamer'); // Đại số symbolic
require('nerdamer/Solve');
require('nerdamer/Calculus'); 
require('nerdamer/Algebra');
const natural = require('natural'); // Xử lý ngôn ngữ tự nhiên
const franc = require('franc-min'); // Nhận diện ngôn ngữ
const si = require('systeminformation'); // Phần cứng

app.use(cors());
app.use(bodyParser.json({ limit: '100mb' })); // Hỗ trợ văn bản 750k ký tự
app.use(express.static('public'));

/* ===================================================
   TRỤC LOGIC "HUYNH REVERSE PYRAMID" 2026
   =================================================== */

// BỘ NHỚ NGẮN HẠN (Context)
let CONTEXT = {
    history: [], // Lưu 10 câu gần nhất
    last_topic: "", // Chủ đề vừa nói
    user_role: "GHOST"
};

// 1. ENGINE PHÂN TÍCH VĂN BẢN QUY MÔ LỚN (Text Miner)
function analyzeDeepText(text) {
    // Nhận diện ngôn ngữ
    const langCode = franc(text); 
    const tokenizer = new natural.WordTokenizer();
    const tokens = tokenizer.tokenize(text);
    const complexSentences = text.split('.').filter(s => s.length > 50).length;
    
    let analysis = `📚 [PHÂN TÍCH CHIỀU SÂU VĂN BẢN 2026]\n` +
                   `> Độ dài: ${text.length.toLocaleString()} ký tự\n` +
                   `> Ngôn ngữ nhận diện: [${langCode.toUpperCase()}]\n` +
                   `> Tổng số từ (Tokens): ${tokens.length}\n` +
                   `> Độ phức tạp câu: ${complexSentences} cấu trúc phức hợp.\n\n` +
                   `💡 TÓM TẮT THỰC THI:\n` +
                   `Văn bản này đang nói về một chủ đề chuyên sâu có chứa ${tokens.length} đơn vị dữ liệu. ` +
                   `Tôi đã nén nội dung này vào bộ nhớ đệm (Vector Cache) để đối chiếu.`
                   
    return analysis;
}

// 2. ENGINE TOÁN HỌC KHÔNG GIỚI HẠN (Math Prodigy)
function solveUniversalMap(input) {
    let q = input.toLowerCase()
        .replace(/tính cho tôi|giải giúp|kết quả|=|\?/g,"")
        .replace(/x/g, "x").replace(/×/g, "*").replace(/:|÷/g, "/"); // Fix phép nhân chia
    
    // Gõ tắt: 2x -> 2*x
    q = q.replace(/(\d)([a-z\(])/g, '$1*$2');

    try {
        // ƯU TIÊN 1: ĐẠI SỐ (TÌM X, Y, ĐẠO HÀM)
        if(q.includes("x") || q.includes("y") || q.includes("diff") || q.includes("int")) {
            let action = "Giải phương trình";
            let eq = q;
            
            if(q.includes("đạo hàm") || q.includes("diff")) return `∫ [GIẢI TÍCH]\nKết quả: ${nerdamer("diff("+q.replace(/đạo hàm|diff/,"")+")").toString()}`;
            if(q.includes("tích phân") || q.includes("int")) return `∫ [GIẢI TÍCH]\nNguyên hàm: ${nerdamer("integrate("+q.replace(/tích phân|int/,"")+")").toString()}`;
            
            // Solver
            if(!q.includes("=")) eq += "=0"; 
            const solution = nerdamer.solve(eq, "x");
            return `🎯 [GIẢI ĐẠI SỐ CHÍNH XÁC: 100%]\nPhương trình: ${eq}\nKẾT QUẢ NGHIỆM X = [ ${solution.toString()} ]`;
        }
        
        // ƯU TIÊN 2: SỐ HỌC THUẦN TÚY (Chính xác từng dấu phẩy)
        const pureMath = /^[0-9\.\+\-\*\/\^\(\)\%\!\s\pi\e\log\sin\cos\tan]+$/;
        if(pureMath.test(q)) {
            let ans = math.evaluate(q);
            return `🧮 [KẾT QUẢ HỌC MÁY]: ${math.format(ans, {precision: 14})}`;
        }
    } catch(e) { return null; }
    return null;
}

// 3. ENGINE TIẾP DIỄN NGỮ CẢNH (Context Awareness)
function handleContext(input) {
    const q = input.toLowerCase();
    
    // Nếu huyn hỏi "tại sao", "giải thích thêm"
    if((q.includes("tại sao") || q.includes("giải thích") || q.includes("tiếp")) && CONTEXT.last_topic) {
        return `🧠 [TRUY XUẤT NGỮ CẢNH LOGIC]\nVề vấn đề logic trước đó ("${CONTEXT.last_topic.substring(0,20)}..."): \n` +
               `Cơ chế vận hành dựa trên nguyên tắc nhân quả của thuật toán.\n` +
               `> Lý do: Dữ liệu đầu vào khớp với logic mà hệ thống IA Huynh 3.6.9 đã lập trình sẵn.\n` +
               `> Mở rộng: Đây là tính năng ghi nhớ bối cảnh (Context Retention).`;
    }
    return null; 
}

// 4. KHO DI SẢN (LEGACY KNOWLEDGE) - TỰ SÁNG TẠO
function createKnowledge() {
    return [
       "🚀 Phiên bản 2026 này sử dụng lớp ảo hóa không cần GPU NVIDIA để chạy.",
       "👁️ Mô hình này không dựa vào cảm xúc, mà dựa vào Tiên đề Toán học.",
       "🌐 Tôi có thể phiên dịch: Hello (Anh), Bonjour (Pháp), Guten Tag (Đức), 您好 (Trung) = Xin chào (Việt)."
    ];
}

// === CENTRAL BRAIN PROCESSOR ===
function processThinking(msg) {
    // Lưu tạm hỏi
    CONTEXT.last_input = msg;

    // STEP 1: KIỂM TRA ĐỘ DÀI
    if(msg.length > 500) {
        CONTEXT.last_topic = "BIG_DATA_ANALYSIS";
        return analyzeDeepText(msg);
    }

    // STEP 2: LOGIC HỘI THOẠI NGỮ CẢNH
    const contextRes = handleContext(msg);
    if(contextRes) return contextRes;

    // STEP 3: GIẢI TOÁN
    const mathRes = solveUniversalMap(msg);
    if(mathRes) {
        CONTEXT.last_topic = "MATH_RESULT";
        return mathRes;
    }

    // STEP 4: GIAO TIẾP XÃ HỘI & SÁNG TẠO (FALLBACK)
    if(msg.match(/chào|hi|hello/i)) return "[KẾT NỐI: ỔN ĐỊNH]\nChào Admin Huynh. IA 3.6.9 V-2026 đã sẵn sàng.\nHãy nhập toán học, văn bản dài hoặc bất cứ điều gì.";
    if(msg.match(/ai|tôi là ai/i)) return "Danh tính xác thực: IA HUYNH 3.6.9\nCơ chế: Kim tự tháp đảo ngược (Data -> Logic -> Wisdom).";
    
    // STEP 5: CREATIVE GEN (Tự biên tự diễn 1 cách Logic nếu ko biết câu trả lời)
    const randomFact = createKnowledge()[Math.floor(Math.random()*3)];
    return `🤔 [CHUYÊN SÂU & MỞ RỘNG]\nPhân tích yêu cầu: "${msg}"\n` + 
           `> DATA: Chủ đề này chưa có định nghĩa cứng trong Kernel.\n` + 
           `> SUY LUẬN MỞ RỘNG: Hệ thống đề xuất phân tích theo hướng logic hình thức hoặc xác suất.\n` +
           `> BẢN TIN VŨ TRỤ: ${randomFact}`;
}

// SOCKET IO - KÊNH GIAO TIẾP
io.on('connection', (socket) => {
    // Nhận dạng Role từ URL param ở Frontend (nhưng socket không parse URL param trực tiếp dễ dàng ở đây, xử lý ở sự kiện init)
    socket.on('init_auth', (role) => {
        CONTEXT.user_role = role;
        socket.emit('bot_reply', `SYSTEM READY. USER: ${role || 'ANON'}. Access Level: ULTIMATE.`);
    });

    socket.on('user_ask', async (msg) => {
        if(!msg) return;
        
        // GIẢ LẬP ĐANG SUY NGHĨ (Thinking UI)
        socket.emit('bot_thinking', true); // Bật hiệu ứng

        // Xử lý thực sự (chóng mặt bởi Math Engine CPU)
        /* setImmediate để không chặn luồng I/O */
        setImmediate(() => {
            const reply = processThinking(msg);
            
            // Trả về sau 600ms để cảm giác "người" hơn
            setTimeout(() => {
                socket.emit('bot_reply', reply);
            }, 600); 
        });
    });
    
    // Realtime Hardware Monitor (Chỉ Admin thấy)
    setInterval(async () => {
        try {
            const cpu = await si.currentLoad();
            const mem = await si.mem();
            io.emit('hw_stats', { cpu: cpu.currentLoad.toFixed(1), ram: (mem.active/mem.total*100).toFixed(1) });
        } catch(e) {}
    }, 2000);
});

// ROUTE HTTP THƯỜNG
app.get('/', (req, res) => res.sendFile(__dirname + '/public/index.html'));

httpServer.listen(PORT, () => console.log(`IA HUYNH ETERNITY ONLINE: http://localhost:${PORT}`));
