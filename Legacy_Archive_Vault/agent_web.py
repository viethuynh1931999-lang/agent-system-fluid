from flask import Flask, request, render_template_string
import subprocess
import os

# Khởi tạo ứng dụng Flask (Fix lỗi 'app' not defined)
app = Flask(__name__)

HTML_UI = """
<!DOCTYPE html>
<html>
<head>
    <title>TERMUX AGENT v2</title>
    <style>
        body{background:#000;color:#0f0;font-family:monospace;padding:20px}
        input{background:#111;border:1px solid #0f0;color:#fff;padding:10px;width:70%}
        button{background:#0f0;border:none;padding:10px;font-weight:bold;cursor:pointer}
        #res{white-space:pre-wrap;margin-top:20px;border-top:1px solid #333;padding-top:10px}
    </style>
</head>
<body>
    <h2>🤖 TERMUX CONTROL CENTER</h2>
    <input id="cmd" placeholder="Nhập lệnh (vd: ls -la)...">
    <button onclick="run()">THỰC THI</button>
    <div id="res">Sẵn sàng...</div>
    <script>
        async function run() {
            const c = document.getElementById('cmd').value;
            document.getElementById('res').innerText = "Đang xử lý...";
            try {
                const r = await fetch('/run', {
                    method:'POST', headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({cmd:c})
                });
                const d = await r.json();
                document.getElementById('res').innerText = d.out;
            } catch(e) { document.getElementById('res').innerText = "Lỗi: " + e; }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_UI)

@app.route('/run', methods=['POST'])
def run_cmd():
    data = request.json
    cmd = data.get('cmd')
    try:
        # Giới hạn timeout để tránh treo hệ thống
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, timeout=10)
        return {"out": output.decode('utf-8')}
    except subprocess.CalledProcessError as e:
        return {"out": e.output.decode('utf-8')}
    except Exception as e:
        return {"out": str(e)}

if __name__ == '__main__':
    print("\n✅ AGENT ĐÃ KHÔI PHỤC THÀNH CÔNG!")
    print("🌍 Truy cập Web: http://localhost:8082")
    # Lắng nghe trên mọi IP
    app.run(host='0.0.0.0', port=8082)
