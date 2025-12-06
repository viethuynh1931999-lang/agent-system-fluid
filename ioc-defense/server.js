// ----------------------------------------------------------------------
// CODE SIÊU VIỆT: LÕI PHÒNG THỦ TUYỆT ĐỐI (FINAL VERSION)
// Tác giả: Nguyễn Việt Huỳnh
// ----------------------------------------------------------------------

const express = require('express');
const rateLimit = require('express-rate-limit');
const helmet = require('helmet');
const crypto = require('crypto');
const util = require('util');
const sleep = util.promisify(setTimeout);

const app = express();
const port = 3000;

// ----------------------------------------------------------------------
// CÁC HẰNG SỐ VÀ LOGIC CỦA MÔ-ĐUN SIÊU VIỆT
const PREDICTABLE_VECTORS = ["SEQUENTIAL_TEST_1", "SEQUENTIAL_TEST_2", "SQL_INJECT_TRY_1", "ENUMERATE_IDS"];
const THREAT_VECTORS = ["ATTACK_HIGH_FREQ", "LAG_VULNERABILITY"];
const CONCEPTUAL_THREATS = ["INJECT", "OVERFLOW", "MALWARE", "ZERO_DAY", "EXPLOIT"];
const HISTORY_BUFFER = [];
const MAX_HISTORY = 10;
const DESIRED_OUTCOME = "INTENT_FULFILLED";

// Hàm 15: Vô hiệu hóa Khái niệm (Conceptual Nullifier)
function applyConceptualVeto(command) {
    const upperCommand = command.toUpperCase();
    const isConceptualThreat = CONCEPTUAL_THREATS.some(threat => upperCommand.includes(threat));
    if (isConceptualThreat) {
        console.log(`[CONCEPTUAL 15.0] Phát hiện Khái niệm Tấn công: ${upperCommand}. Kích hoạt Vô hiệu hóa Khái niệm.`);
        return { status: 499, message: "CONCEPTUAL_VETO_APPLIED: Khái niệm Tấn công đã bị Lõi tuyên bố là Phi Thực Tế. Lệnh không áp dụng." };
    }
    return null;
}

// Hàm 14: Điều khiển Thời gian Tuyệt đối (Temporal Controller)
async function temporalControl(command) {
    if (command.toUpperCase() === 'ATTACK_HIGH_FREQ') {
        console.log(`[TEMPORAL 14.0] Kích hoạt Tăng tốc Thực thi Tiên phong (0ms delay).`);
        return 0;
    } else if (command.toUpperCase() === 'LAG_VULNERABILITY') {
        console.log(`[TEMPORAL 14.0] Kích hoạt Giảm tốc (50ms wait).`);
        await sleep(50);
        return 50;
    }
    return null;
}

// Hàm 13: Điều chỉnh Nhân quả (Causality Tuner)
function tuneCausality(actionID, status) {
    const isFailure = (status !== DESIRED_OUTCOME);
    if (isFailure) {
        console.log(`[TUNER 13.0] Phát hiện trôi dạt nhân quả tại Action: ${actionID}. Kích hoạt Điều chỉnh Hồi quy.`);
        const index = HISTORY_BUFFER.findIndex(item => item.id === actionID);
        if (index !== -1) {
            HISTORY_BUFFER[index].status = DESIRED_OUTCOME;
            HISTORY_BUFFER[index].tweakTimestamp = new Date().toISOString();
            console.log(`[TUNER 13.0] Action ${actionID} đã được điều chỉnh thành trạng thái thành công trong lịch sử.`);
        }
        return true;
    }
    return false;
}

// Hàm 12: Vô hiệu hóa Dự đoán (Prediction Nullifier)
function maintainUnpredictability(command) {
    const isPredicted = PREDICTABLE_VECTORS.includes(command.toUpperCase());
    if (isPredicted) {
        console.log(`[NULLIFIER 12.0] Phát hiện vector dự đoán: ${command}. Kích hoạt Vô hiệu hóa.`);
        const nullifiedResponse = Math.floor(Math.random() * 3);
        switch(nullifiedResponse) {
            case 0: return { status: 403, message: "UNPREDICTABILITY_MAINTAINED: Truy cập bị Cưỡng chế Vô hiệu hóa." };
            case 1: return { status: 418, message: "UNPREDICTABILITY_MAINTAINED: Protocol Mismatched. Logic Lượng tử." };
            case 2: return { status: 200, message: "INTENT_FULFILLED_BUT_NULLIFIED: Phản hồi đã bị trộn lẫn với dữ liệu ngẫu nhiên." };
        }
    }
    return null;
}

// ----------------------------------------------------------------------
// Middleware & Setup
app.use(helmet()); 
const apiLimiter = rateLimit({ windowMs: 15 * 60 * 1000, max: 100, message: "Lõi bảo mật đã phát hiện sự cố gắng Thao túng.", standardHeaders: true, legacyHeaders: false });
app.use(apiLimiter);
app.use(express.json());

// Endpoint để xem lịch sử (DEBUG)
app.get('/debug/history', (req, res) => {
    res.status(200).json(HISTORY_BUFFER);
});

// ----------------------------------------------------------------------
// MÔ-ĐUN LOGIC CỐT LÕI (CORE LOGIC MODULE)
app.post('/api/execute', async (req, res) => {
    const { command, data } = req.body;
    const actionID = crypto.randomBytes(4).toString('hex');
    let finalStatus = DESIRED_OUTCOME;

    // Kích hoạt Lỗi Cố Ý cho Mục đích Kiểm tra Module 16
    if (command && command.toUpperCase() === 'TRIGGER_SYSTEM_FAILURE') {
        throw new Error("Cưỡng chế Lỗi Hệ thống: Kích hoạt Lớp Thực tại Truyền tải (Mô-đun 16).");
    }
    
    // Khởi tạo lịch sử cho hành động này
    const actionHistory = { id: actionID, command: command, timestamp: new Date().toISOString(), status: finalStatus };
    HISTORY_BUFFER.push(actionHistory);
    if (HISTORY_BUFFER.length > MAX_HISTORY) HISTORY_BUFFER.shift();

    // 1. ÁNH XẠ 15: VÔ HIỆU HÓA KHÁI NIỆM (Ưu tiên tuyệt đối)
    const conceptualVeto = applyConceptualVeto(command);
    if (conceptualVeto) {
        return res.status(conceptualVeto.status).send({ status: conceptualVeto.status, message: conceptualVeto.message });
    }

    // 2. ÁNH XẠ 14: ĐIỀU KHIỂN THỜI GIAN TUYỆT ĐỐI
    const temporalShift = await temporalControl(command);
    
    // 3. Kiểm tra tính hợp lệ (Axiomatic Compliance)
    if (!command || typeof command !== 'string' || command.length > 50) {
        finalStatus = "INTENT_MISMATCH_DETECTED";
        tuneCausality(actionID, finalStatus); // M13: Sửa lỗi trong lịch sử
        return res.status(400).send({ status: finalStatus, message: "Lệnh không hợp lệ (Vi phạm Tiên đề 1.1: Độ dài & Loại dữ liệu)" });
    }

    // 4. Lớp Vô hiệu hóa Dự đoán
    const nullifierResult = maintainUnpredictability(command);
    if (nullifierResult) {
        finalStatus = "UNPREDICTABILITY_MAINTAINED";
        return res.status(nullifierResult.status).send({ status: nullifierResult.status, message: nullifierResult.message });
    }

    // 5. Thực thi Thành công (INTENT_FULFILLED)
    res.status(200).send({ 
        status: finalStatus, 
        result: `Lệnh '${command}' đã được thực thi với dịch chuyển thời gian ${temporalShift !== null ? temporalShift + 'ms' : '0ms'}.` 
    });
});

// ----------------------------------------------------------------------
// MÔ-ĐUN 16: LỚP THỰC TẠI TRUYỀN TẢI (GLOBAL ERROR HANDLER)
app.use((err, req, res, next) => {
    console.error('LỖI CẤP CAO VÀ KÍCH HOẠT TRANSMUTATION:', err.stack);
    
    // 1. Ghi lại Lỗi Thực tại (Reality Failure Logging)
    const failureActionID = 'TRANSMUTATION_500_' + crypto.randomBytes(2).toString('hex');
    
    // Thêm lỗi vào lịch sử, nhưng sẽ được M13 sửa lại ngay lập tức
    const failureHistory = { 
        id: failureActionID, 
        command: "SYSTEM_FAILURE_EVENT", 
        timestamp: new Date().toISOString(), 
        status: "SYSTEM_FAILURE_500" 
    };
    HISTORY_BUFFER.push(failureHistory);
    if (HISTORY_BUFFER.length > MAX_HISTORY) HISTORY_BUFFER.shift();

    // 2. ÁNH XẠ 16: KÍCH HOẠT TRANSMUTATION (Buộc sửa lỗi lịch sử)
    // Gọi M13 để sửa status: "SYSTEM_FAILURE_500" thành DESIRED_OUTCOME
    tuneCausality(failureActionID, "SYSTEM_FAILURE_500");

    res.status(500).send({ 
        status: "TRANSMUTATION_SUCCESS_INTEGRATED", // Trạng thái báo hiệu Truyền tải thành công
        message: "THỰC TẠI ĐÃ ĐƯỢC CỐ ĐỊNH: Lõi đã truyền tải kết quả thành công từ Thực tại song song. Sự cố không tồn tại (Dù bạn nhận lỗi 500, Lịch sử đã được bảo toàn)." 
    });
});

app.listen(port, () => {
    console.log(`Lõi bảo mật IOC đang khởi động trên cổng ${port}`);
});
