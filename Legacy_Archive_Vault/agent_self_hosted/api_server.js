const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const math = require('mathjs'); 
const nerdamer = require('nerdamer');
require('nerdamer/Solve');
const stringSimilarity = require('string-similarity');

const app = express();
const PORT = 8082;

app.use(cors());
app.use(bodyParser.json());
app.use(express.static('public'));

/* --- 1. KHO DỮ LIỆU CỐ ĐỊNH (DATA SOURCES) --- */
const GENERAL_DB = {
    "hàn mặc tử": "Hàn Mặc Tử là nhà thơ lớn của Việt Nam, khởi đầu dòng thơ lãng mạn hiện đại.\nTác phẩm: 'Đây thôn Vĩ Dạ', 'Mùa xuân chín'...",
    "tại sao 1+1=2": "Đó là quy ước cơ bản của hệ thập phân. 1 đơn vị cộng 1 đơn vị gộp lại thành 2.",
    "ý nghĩa": "Ý nghĩa là giá trị nội tại hoặc mục đích tồn tại của một hiện tượng/sự vật.",
    "chào": "Hệ thống Tư duy Logic Huynh AI V66.0 sẵn sàng.",
};

/* --- 2. BỘ VI XỬ LÝ (ENGINE CLASS) --- */
class LogicMaster {
    
    // Hàm này dọn dẹp rác cực mạnh (??, dấu =, chữ thừa)
    cleaner(input) {
        let s = input.toLowerCase();
        // Thay thế ký hiệu đặc biệt
        s = s.replace(/×/g, "*").replace(/÷/g, "/").replace(/:/g, "/");
        // Xóa sạch các ký tự phi toán học gây nhiễu
        // Giữ lại dấu chấm than (!) cho giai thừa
        return s.replace(/tính|kết quả|là bao nhiêu|[=?_]+/g, "").trim();
    }

    // 🧠 NODE 1: MODULE GIẢI THÍCH "TẠI SAO" (LOGIC REASONING NEW!)
    tryExplainPhysics(input) {
        const q = input.toLowerCase();
        
        // Phát hiện mẫu câu: "Tại sao A [và/khác] B" (Logic so sánh)
        if (q.includes("tại sao") || q.includes("giải thích")) {
            
            // Xử lý so sánh toán học: "Tại sao 1+1 và 1x1 không = 1"
            // Bóc tách các cụm số học trong câu
            const mathParts = q.match(/[\d\+\-\*\/\^\(\)]+/g); // Ví dụ bắt được ['1+1', '1*1', '1']
            
            if (mathParts && mathParts.length >= 2) {
                let explanations = [];
                for (let part of mathParts) {
                    try {
                        let val = math.evaluate(part);
                        let reason = (part.includes("+")) ? "(Phép cộng: Gộp lượng)" : 
                                     (part.includes("*")) ? "(Phép nhân: Gấp lượng)" : "(Giá trị gốc)";
                        explanations.push(`- '${part}' = ${val} ${reason}`);
                    } catch(e) {}
                }
                
                return {
                    msg: `💡 [GIẢI THÍCH LOGIC TOÁN]\nBẢN CHẤT:\n${explanations.join("\n")}\n\n-> KẾT LUẬN: Chúng cho ra giá trị khác nhau vì bản chất Toán tử (+) và (*) tác động lên số theo quy luật khác nhau.`,
                    tag: "[LOGIC REASON]", type: "info"
                };
            }
        }
        return null;
    }

    // 🧠 NODE 2: TÍNH TOÁN SỐ HỌC
    tryMathExecute(input) {
        let cleanQ = this.cleaner(input);
        
        // Kiểm tra xem sau khi dọn sạch, nó có phải phép toán không
        if (/^[\d\.\+\-\*\/\^\(\)\!\%]+$/.test(cleanQ)) {
            try {
                let ans = math.evaluate(cleanQ);
                return { msg: `🧮 [KẾT QUẢ]: ${ans}`, type: 'success', tag: '[BASIC MATH]' };
            } catch (e) { }
        }
        return null; // Không phải toán đơn thuần
    }

    // 🧠 NODE 3: TÌM X (ĐẠI SỐ)
    tryAlgebra(input) {
        if (input.toLowerCase().includes("tìm x") || input.includes("x")) {
            try {
                let eq = this.cleaner(input).replace(/=/g, "==");
                if (!eq.includes("==")) eq += "==0"; // Tự thêm =0 nếu thiếu
                // Fix lỗi 2x -> 2*x
                eq = eq.replace(/(\d)([a-z\(])/g, '$1*$2');
                
                let res = nerdamer.solve(eq, "x");
                return { msg: `🎯 [TÌM ẨN SỐ]\nPt: ${eq.replace("==", "=")}\n-> X = ${res.toString()}`, type: "success", tag: '[ALGEBRA]' };
            } catch(e) {}
        }
        return null;
    }

    // 🧠 NODE 4: TRI THỨC VĂN HÓA (Fuzzy Search)
    tryKnowledge(input) {
        const keys = Object.keys(GENERAL_DB);
        const match = stringSimilarity.findBestMatch(input.toLowerCase(), keys);
        
        // Tìm thấy độ khớp > 0.35 (ví dụ 'thơ hàn mặc tử' khớp 'hàn mặc tử')
        if (match.bestMatch.rating > 0.35) {
            return {
                msg: `📖 [TỪ ĐIỂN TRI THỨC]\nTừ khóa: '${match.bestMatch.target.toUpperCase()}'\n> ${GENERAL_DB[match.bestMatch.target]}`,
                tag: "[WIKI-LITE]", type: "info"
            };
        }
        return null;
    }

    // MAIN ROUTER
    run(input) {
        // Thứ tự ưu tiên logic
        let res = this.tryExplainPhysics(input) || 
                  this.tryMathExecute(input) || 
                  this.tryAlgebra(input) || 
                  this.tryKnowledge(input);

        if (res) return res;

        // Fallback: Chế độ Echo thông minh
        console.log("Input lạ: ", input);
        return {
            msg: `🤔 Lệnh [${input}] quá phức tạp hoặc chưa được dạy.\n> Cơ chế: Bạn hãy thử chia nhỏ câu hỏi.\n> Ví dụ: 'tính 1+1' thay vì 'tại sao 1+1'.`,
            tag: "[UNKNOWN]", type: "warning"
        };
    }
}

const Brain = new LogicMaster();

app.post('/ask', async (req, res) => {
    try {
        const kq = Brain.run(req.body.question || "0");
        res.json({ answer: kq.msg, status_tag: kq.tag, msg_type: kq.type });
    } catch (e) { res.json({ answer: "System Panic." }); }
});

app.listen(PORT, () => console.log(`HUYNH AI LOGIC MASTER ONLINE (${PORT})`));
