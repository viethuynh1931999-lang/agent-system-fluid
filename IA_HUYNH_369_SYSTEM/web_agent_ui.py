import os
import subprocess
from flask import Flask, request, render_template_string

# Cấu hình Flask
app = Flask(__name__)

# Thư mục gốc của dự án
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(PROJECT_ROOT, "web_history.txt")
MAX_HISTORY_LINES = 10 # Giới hạn 10 lệnh gần nhất

# --- CÁC HÀM XỬ LÝ LỊCH SỬ ---
def load_history():
    """Tải lịch sử lệnh từ file."""
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            # Chỉ lấy MAX_HISTORY_LINES dòng cuối cùng (các lệnh gần nhất)
            return f.readlines()[-MAX_HISTORY_LINES:]
    except Exception:
        return []

def save_history(command):
    """Ghi lệnh mới vào cuối file lịch sử."""
    try:
        with open(HISTORY_FILE, 'a', encoding='utf-8') as f:
            f.write(command.strip() + '\n')
    except Exception:
        pass
# ------------------------------


# Mã HTML đơn giản cho giao diện người dùng
HTML_TEMPLATE = """
<!doctype html>
<title>IA.HUYNH 3.6.9 - WEB UI</title>
<style>
    body { font-family: monospace; background-color: #1e1e1e; color: #00ff00; margin: 20px; }
    h1 { color: #00bfff; }
    #container { display: flex; gap: 20px; }
    #main-content { flex: 3; }
    #history-panel { flex: 1; background-color: #333; padding: 10px; border: 1px solid #555; height: 500px; overflow-y: auto; }
    input[type=text] {
        width: 80%;
        padding: 10px;
        margin: 8px 0;
        display: inline-block;
        border: 2px solid #00bfff;
        box-sizing: border-box;
        background-color: #333;
        color: #00ff00;
        font-family: monospace;
    }
    input[type=submit] {
        background-color: #00bfff;
        color: white;
        padding: 10px 15px;
        border: none;
        cursor: pointer;
    }
    pre {
        background-color: #333;
        padding: 15px;
        border: 1px solid #00bfff;
        white-space: pre-wrap;
    }
</style>
<h1>IA.HUYNH 3.6.9 Mini OS Lite</h1>
<h2>TẦNG 8: WEB UI</h2>

<div id="container">
    <div id="main-content">
        <form method="post">
            <input type="text" name="command" placeholder="Nhập lệnh (vd: storage tạo, logic 10 5 30)" autofocus>
            <input type="submit" value="Thực thi">
        </form>
        {% if output %}
            <hr>
            <h3>KẾT QUẢ THỰC THI (LỆNH: {{ executed_command }})</h3>
            <pre>{{ output }}</pre>
        {% endif %}
        <hr>
        <p style="color: #ccc;">Lưu ý: Web UI hiện chỉ hỗ trợ các lệnh T2, T4, T7, T9.</p>
    </div>
    
    <div id="history-panel">
        <h3>LỊCH SỬ LỆNH ({{ history|length }}/{{ max_lines }} gần nhất)</h3>
        <hr>
        {% for line in history %}
            <div style="margin-bottom: 5px; color: #aaa;"> > {{ line|trim }}</div>
        {% endfor %}
    </div>
</div>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    output = None
    executed_command = None
    
    if request.method == 'POST':
        command = request.form.get('command')
        if command:
            executed_command = command
            save_history(command) # Ghi lệnh vào lịch sử
            output = execute_mini_os_command(command)
            
    history_list = load_history()
    
    return render_template_string(HTML_TEMPLATE, 
                                  output=output, 
                                  executed_command=executed_command,
                                  history=history_list,
                                  max_lines=MAX_HISTORY_LINES)

def execute_mini_os_command(command):
    """Gọi Module Core và lấy đầu ra."""
    try:
        full_command_lower = command.lower().strip()
        parts = full_command_lower.split()
        if not parts:
            return "[!] Lỗi: Vui lòng nhập lệnh."
        
        command_list = None
        first_word = parts[0]

        # Định tuyến các Tầng
        if full_command_lower in ["cấu trúc", "tree"]:
            command_list = ['python', os.path.join(PROJECT_ROOT, 'Legacy_Vault', 'agent_tree_analyzer.py')]
        elif full_command_lower in ["ghi nhớ", "memory"]:
            command_list = ['python', os.path.join(PROJECT_ROOT, 'Layer_4_Memory.py')]
        elif first_word in ["logic", "sắp xếp"] and len(parts) >= 3: # Cần ít nhất 2 số
            numbers_to_sort = []
            for item in parts[1:]:
                try:
                    int(item)
                    numbers_to_sort.append(item)
                except ValueError:
                    pass 
            if len(numbers_to_sort) < 2: 
                 return "LỖI LOGIC: Cần ít nhất 2 số nguyên để sắp xếp."
            
            command_list = ['python', os.path.join(PROJECT_ROOT, 'Legacy_Vault', 'asa_quantum_logic.py')] + numbers_to_sort

        elif first_word in ["storage", "lưu trữ"] and len(parts) >= 2:
            action = parts[1].lower()
            # Sử dụng các từ khóa không dấu 1 từ để tránh lỗi mã hóa/phân tích
            if action in ["tao", "tạo", "create"]:
                action_final = "tạo"
            elif action in ["kiem", "kiểm", "check"]: 
                action_final = "kiểm tra" # Gửi tham số đầy đủ cho script con
            elif action in ["xoa", "xóa", "delete"]:
                action_final = "xóa"
            else:
                return "LỖI STORAGE: Hành động không hợp lệ. Chọn 'tạo', 'kiểm tra', hoặc 'xóa'."
            
            command_list = ['python', os.path.join(PROJECT_ROOT, 'Layer_2_Storage.py'), action_final]
        
        else:
            return f"[!] Không tìm thấy module Web UI hỗ trợ cho lệnh '{command}'."

        # Thực thi lệnh con
        result = subprocess.run(
            command_list,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
            cwd=PROJECT_ROOT
        )
        
        output = result.stdout + result.stderr
        
        if not output.strip():
            return f"--- [ LỆNH CON HOÀN TẤT ] ---\n[Không có đầu ra hiển thị.]"
            
        return output

    except Exception as e:
        return f"LỖI THỰC THI (Web Agent): {str(e)}"

if __name__ == '__main__':
    # Chạy Flask ở port 8000
    if not os.path.exists(HISTORY_FILE):
        open(HISTORY_FILE, 'w').close() # Tạo file history nếu chưa có
    app.run(host='0.0.0.0', port=8000, debug=True)

