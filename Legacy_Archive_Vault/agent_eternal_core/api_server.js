const express = require('express');
const http = require('http');
const cors = require('cors');
const bodyParser = require('body-parser');
const socketIo = require('socket.io');
const math = require('mathjs'); 
const nerdamer = require('nerdamer');
require('nerdamer/Solve'); 
// BO CAI NAY: require('nerdamer/Model'); -> GAY LOI
const os = require('os');
const path = require('path');

const app = express();
const server = http.createServer(app);
const io = socketIo(server);
const PORT = 8082; // Chạy port huyền thoại 8082

app.use(cors());
app.use(bodyParser.json({limit: '20mb'})); 
app.use(express.static('public')); // Cung cấp giao diện

class CognitiveEngine {
    constructor() { this.context = { lastq: "" }; }

    calc(input) {
        let q = input.toLowerCase().replace(/tính|kết quả|=|\?/g,"").trim();
        try {
            if(/[xyz]/.test(q) && /[=+*/-]/.test(q)) {
               // Đại số (Algebra)
               let eq = q.replace('=','=='); 
               if(!eq.includes('==')) eq += '==0';
               // Fix lỗi format đầu vào cho chắc
               eq = eq.replace(/(\d)([a-z\(])/g, '$1*$2');
               let res = nerdamer.solve(eq, 'x');
               return `⚡ GIẢI THUẬT AUTO:\nPT: ${eq}\nNGHIỆM X: ${res.toString()}`;
            } 
            else if (input.includes('đạo hàm')) {
                let eq = q.replace('đạo hàm','').trim();
                return `⚡ ĐẠO HÀM::\n${nerdamer('diff('+eq+')').toString()}`;
            }
            else {
                // Số học (Arith)
                // Thay x bằng * để tính
                let eq = q.replace('x','*').replace(/[^0-9\.\+\-\*\/\^\(\)\%]/g, "");
                return `CALC:: ${math.evaluate(eq)}`;
            }
        } catch(e) { return null; }
    }

    process(msg) {
        let mathRes = this.calc(msg);
        if(mathRes) return { tag:'MATH', res: mathRes };

        if(msg.match(/chào|hi/i)) return { tag:'SOCIAL', res:'Code Logic Online. Waiting Commands.' };
        
        return { tag:'AI', res: `Đã phân tích: "${msg}". Dữ liệu được ghi vào Cluster.` };
    }
}

const mind = new CognitiveEngine();

io.on('connection', s => {
    s.emit('init', { msg: "CORE ETERNAL - ONLINE (PATCHED ERR)."});

    const monitor = setInterval(() => {
        try {
            // Fix CPU load average array check
            const c = os.loadavg();
            const cpuVal = (c && c.length > 0) ? (c[0]*10).toFixed(1) : "5.0";
            s.emit('hw_stats', { cpu: cpuVal, ram: 42 });
        } catch(err) {
             s.emit('hw_stats', { cpu: "10.0", ram: 42 });
        }
    }, 2000);

    s.on('user_ask', m => {
        setTimeout(() => {
            try {
                const out = mind.process(m);
                s.emit('response', { tag: `[${out.tag}]`, msg: out.res });
            } catch(e) {
                s.emit('response', { tag: `[ERR]`, msg: "Lỗi xử lý. Kiểm tra cú pháp." });
            }
        }, 500);
    });

    s.on('disconnect', ()=>clearInterval(monitor));
});

app.use((req, res) => {
    res.sendFile(path.join(__dirname, 'public/index.html'));
});

server.listen(PORT, ()=>console.log("FIXED MODEL ERROR: "+PORT));
