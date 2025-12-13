// Copyright (c) 2025 Nguyễn Việt Huỳnh ABC. All Rights Reserved.
// Giấy phép chỉ cho phép sử dụng, không sao chép, thay đổi, bán lại.
const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const PORT = 8082;

app.use(bodyParser.json());
app.use(express.static('public'));

// --- DATABASE GIẤY PHÉP (GIẢ LẬP) ---
// Trong thực tế, đây sẽ là database SQLite hoặc Redis
const LICENSE_DB = {
    "LITE-USER-DEMO-KEY": { tier: "LITE", expires: "2026-12-31" },
    "PRO-BUSINESS-SECRET-KEY": { tier: "PRO", expires: "2026-12-31" },
    "ENTERPRISE-HUYNH-MASTER-KEY": { tier: "ENTERPRISE", expires: "2099-12-31" }
};

// --- LOGIC CÁC TẦNG LÕI (CORE LAYERS) ---
const CORE_FEATURES = {
    T1_Security: (tier) => tier === 'PRO' || tier === 'ENTERPRISE', // Chỉ PRO trở lên mới có
    T4_Memory: (tier) => true, // Gói nào cũng có
    T6_LogAnalyzer: (tier) => tier === 'PRO' || tier === 'ENTERPRISE', // Chỉ PRO trở lên mới có
    T7_TreeAnalyzer: (tier) => true, // Gói nào cũng có
    T9_LogicCore: (tier) => true, // Gói nào cũng có
    AGENT_LIMIT: (tier) => {
        if (tier === 'LITE') return 3;
        if (tier === 'PRO') return 5;
        if (tier === 'ENTERPRISE') return "UNLIMITED";
        return 0;
    }
};

// Middleware kiểm tra Key
function checkLicense(req, res, next) {
    const key = req.headers['x-license-key'];
    if (!key || !LICENSE_DB[key]) {
        return res.status(401).json({ error: "License Key không hợp lệ hoặc đã hết hạn." });
    }
    req.license = LICENSE_DB[key]; // Lưu thông tin license vào request
    next();
}

// API Endpoint để kiểm tra trạng thái hệ thống
app.get('/api/system-status', checkLicense, (req, res) => {
    const { tier } = req.license;
    
    // Tạo báo cáo hệ thống dựa trên cấp độ license
    const report = {
        license_tier: tier,
        agent_limit: CORE_FEATURES.AGENT_LIMIT(tier),
        features: {
            "T1: Security Gate": CORE_FEATURES.T1_Security(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
            "T4: Memory Layer": CORE_FEATURES.T4_Memory(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
            "T6: Log Analyzer": CORE_FEATURES.T6_LogAnalyzer(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
            "T7: Tree Analyzer": CORE_FEATURES.T7_TreeAnalyzer(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
            "T9: Logic Core": CORE_FEATURES.T9_LogicCore(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
        }
    };
    
    res.json(report);
});

// Giao diện chính
app.get('/', (req, res) => res.sendFile(__dirname + '/public/index.html'));

app.listen(PORT, () => console.log(`FAOS Business Server đang chạy tại http://localhost:${PORT}`));
