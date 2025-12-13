// Copyright (c) 2025 Nguyễn Việt Huỳnh ABC. All Rights Reserved.
const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const PORT = 8082;

app.use(bodyParser.json());
app.use(express.static('public'));

// Database Giấy phép
const LICENSE_DB = {
    "LITE-USER-DEMO-KEY": { tier: "LITE" },
    "PRO-BUSINESS-SECRET-KEY": { tier: "PRO" }
};

// Logic các tầng lõi
const CORE_FEATURES = {
    T1_Security: (tier) => tier === 'PRO',
    T6_LogAnalyzer: (tier) => tier === 'PRO',
    T4_Memory: () => true,
    T7_TreeAnalyzer: () => true,
    T9_LogicCore: () => true
};

// Middleware kiểm tra Key (Đã sửa lại thành 'x-license-key')
function checkLicense(req, res, next) {
    const key = req.headers['x-license-key'];
    if (!key || !LICENSE_DB[key]) {
        return res.status(401).json({ error: "License Key không hợp lệ." });
    }
    req.license = LICENSE_DB[key];
    next();
}

// Endpoint CHUẨN để kiểm tra (Sửa từ /api/health thành /api/system-status)
app.get('/api/system-status', checkLicense, (req, res) => {
    const { tier } = req.license;
    const report = {
        license_tier: tier,
        features: {
            "T1: Security Gate": CORE_FEATURES.T1_Security(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
            "T6: Log Analyzer": CORE_FEATURES.T6_LogAnalyzer(tier) ? "✅ UNLOCKED" : "🔒 LOCKED",
            "T4, T7, T9": CORE_FEATURES.T4_Memory() ? "✅ UNLOCKED" : "🔒 LOCKED"
        }
    };
    res.json(report);
});

// Phục vụ các trang giao diện
app.get('/', (req, res) => res.sendFile(__dirname + '/public/index.html'));
app.get('/core.html', (req, res) => res.sendFile(__dirname + '/public/core.html'));

app.listen(PORT, () => console.log(`FAOS Final Server đang chạy tại http://localhost:${PORT}`));
