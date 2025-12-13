import os
import sys
import subprocess
import time
import threading
from difflib import get_close_matches 
from datetime import datetime

# --- CẤU HÌNH KIẾN TRÚC 3.6.9 ---
BASE_PATH = os.getcwd()
VAULT_PATH = os.path.join(BASE_PATH, 'Legacy_Vault')
LAYER9_PATH = os.path.join(BASE_PATH, 'Layer_9_Spirit')
LOG_FILE = os.path.join(BASE_PATH, "system_20251213.log") # Đường dẫn cố định

SKILL_MAP = {
    "bảo mật": "agent_gate_security.py",
    "mã hóa": "agent_gate_security.py",
    "giải mã": "agent_gate_security.py",
    "auth": "agent_gate_security.py", 
    "phân tích log": "agent_log_analyzer.py",
    "log analyzer": "agent_log_analyzer.py", 
    "cấu trúc": "agent_tree_analyzer.py", 
    "tree": "agent_tree_analyzer.py", 
    "logic": "asa_quantum_logic.py", 
    "sắp xếp": "asa_quantum_logic.py", 
    "ghi nhớ": "Layer_4_Memory.py", 
    "memory": "Layer_4_Memory.py", 
    "storage": "Layer_2_Storage.py", 
    "lưu trữ": "Layer_2_Storage.py", 
    "tâm sự": "ia_huynh_eternity",
    "dọn dẹp": "asa_core_optimization.sh",
}

# Lấy tất cả các từ khóa lệnh để loại trừ khi truyền tham số
COMMAND_KEYWORDS = set(SKILL_MAP.keys())

class MiniOS_369_Lite:
    def __init__(self):
        self.status = "SLEEPING"
        self.last_log = "Initializing Pure Python Core..."
        self.stop_event = threading.Event()

    def write_log(self, message):
        """Ghi tin nhắn có dấu thời gian vào file log."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message.strip()}\n"
        try:
            with open(LOG_FILE, 'a', encoding='utf8') as f:
                f.write(log_entry)
        except Exception:
            pass # Bỏ qua lỗi ghi log để không làm sập Core

    def find_legacy_asset(self, intent):
        full_intent_lower = intent.lower()
        parts = full_intent_lower.split()
        if not parts: return None

        # 1. KIỂM TRA CHÍNH XÁC CÁC LỆNH GHÉP (Ưu tiên)
        
        # Lệnh T4
        if full_intent_lower.startswith("ghi nhớ") or parts[0] == "memory":
             return os.path.join(BASE_PATH, SKILL_MAP["ghi nhớ"])

        # Lệnh T1
        if parts[0] in ["mã", "mã hóa", "giải", "giải mã", "bảo mật", "auth"]:
             return os.path.join(VAULT_PATH, SKILL_MAP["bảo mật"])

        # Lệnh T6: PHÂN TÍCH LOG
        if full_intent_lower.startswith("phân tích log") or full_intent_lower.startswith("phan tich log"):
            return os.path.join(VAULT_PATH, SKILL_MAP["phân tích log"])
            
        # 2. Dùng difflib cho các lệnh đơn (như logic, tree, storage)
        available_skills = list(SKILL_MAP.keys())
        matches = get_close_matches(parts[0], available_skills, n=1, cutoff=0.5) 
        
        if matches:
            skill_name = SKILL_MAP[matches[0]]
            
            # Kiểm tra trong VAULT, BASE_PATH, và Layer_9
            for path in [VAULT_PATH, BASE_PATH, LAYER9_PATH]:
                asset_path = os.path.join(path, skill_name)
                if os.path.exists(asset_path): return asset_path

        return None

    def execute_from_vault(self, asset_path, command_input):
        asset_name = os.path.basename(asset_path)
        self.status = f"AWAKENING: {asset_name}"
        
        # Ghi log khởi đầu
        self.write_log(f"--- [ STARTING: {asset_name} | Command: {command_input} ] ---")
        print(f"--- [ EXECUTING: {asset_name} ] ---")
        
        command = []
        input_parts = command_input.lower().split() 
        first_word = input_parts[0]
        
        # --- Logic Xử lý Tham số (Không thay đổi) ---
        if asset_name == "asa_quantum_logic.py":
            numbers_to_sort = []
            for item in input_parts[1:]:
                try: int(item); numbers_to_sort.append(item)
                except ValueError: pass 
            if len(numbers_to_sort) < 2: 
                 self.last_log = "LỖI LOGIC: Cần ít nhất 2 số nguyên để sắp xếp."
                 self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
            command = ['python', asset_path] + numbers_to_sort
        elif asset_name == "Layer_2_Storage.py":
            if len(input_parts) < 2:
                self.last_log = "LỖỖI STORAGE: Cần cú pháp 'storage <create | check | delete>'."
                self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
            action = input_parts[1].lower()
            if action not in ["tao", "kiểm", "kiem", "xoa", "xóa", "check", "create", "delete"]:
                self.last_log = "LỖI STORAGE: Hành động không hợp lệ. Chọn 'create', 'check', 'delete' (Hoặc 'tạo', 'kiểm', 'xóa')."
                self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
            command = ['python', asset_path, action]
        elif asset_name == "agent_gate_security.py":
            # (Logic T1 tương tự)
            if len(input_parts) < 2:
                 self.last_log = "LỖI BẢO MẬT: Phải có tham số (văn bản/mật khẩu) sau lệnh."
                 self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
            mode_arg = None
            if input_parts[0] == "auth":
                 mode_arg = "auth"; text_arg = " ".join(input_parts[1:]) 
            else:
                text_arg_parts = [];
                for part in input_parts:
                    if part in ["mã hóa", "mã"]: mode_arg = "mã hóa"; continue
                    elif part in ["giải mã", "giải"]: mode_arg = "giải mã"; continue
                    if mode_arg: text_arg_parts.append(part)
                text_arg = " ".join(text_arg_parts).strip()
                if not mode_arg: self.last_log = "LỖI BẢO MẬT: Phải chỉ định 'mã hóa'/'giải mã'/'auth'."; self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
                if not text_arg: self.last_log = "LỖI BẢO MẬT: Văn bản/Mật khẩu không được bỏ trống."; self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
            command = ['python', asset_path, mode_arg, text_arg]
        elif asset_name == "agent_log_analyzer.py":
            log_file_path = LOG_FILE
            command = ['python', asset_path, log_file_path] 
        elif asset_name == "Layer_4_Memory.py":
            command = ['python', asset_path]
        elif asset_name == "agent_tree_analyzer.py":
            command = ['python', asset_path]
        elif asset_path.endswith(".py"): 
            command = ['python', asset_path]
        elif asset_path.endswith(".sh") or os.access(asset_path, os.X_OK):
            command = ['bash', asset_path]
        else:
             self.last_log = "ERROR: Unknown asset type."; self.write_log(f"LỖI: {self.last_log}"); self.status = "SLEEPING"; return
        # --- Kết thúc Logic Xử lý Tham số ---
        
        try:
            process = subprocess.run(command, capture_output=True, text=True, timeout=15, check=False)
            
            # Log output của script con (stdout/stderr)
            output = process.stdout + process.stderr
            self.last_log = f"{output or '[No Output]'}"
            self.write_log(f"--- [ EXECUTION DONE ] ---")
            print(f"--- [ EXECUTION DONE ] ---\n")
            
        except Exception as e: 
            self.last_log = f"ASSET FAILED: {str(e)}"
            self.write_log(f"--- [ EXECUTION FAILED: {self.last_log} ] ---")
            print(f"--- [ EXECUTION FAILED ] ---")
            
        self.status = "SLEEPING"


    def heartbeat(self):
        while not self.stop_event.is_set():
            time.sleep(3)

    def run(self):
        monitor_thread = threading.Thread(target=self.heartbeat)
        monitor_thread.daemon = True
        monitor_thread.start()

        print("\n" + "="*40)
        print(" IA.HUYNH 3.6.9 - PURE PYTHON CORE")
        print(" Gõ 'exit' để tắt. Hoàn toàn không cần cài đặt gì thêm.")
        print("="*40 + "\n")

        # Tạo file log nếu chưa có
        if not os.path.exists(LOG_FILE):
             open(LOG_FILE, 'w', encoding='utf8').close()

        while True:
            try:
                command = input(f"\n[{self.status}] HuynhOS> ")
                if command.lower() == 'exit': self.stop_event.set(); break
                
                input_parts = command.split()
                if not input_parts: continue
                
                asset = self.find_legacy_asset(command) 
                if asset:
                    t = threading.Thread(target=self.execute_from_vault, args=(asset, command))
                    t.start()
                    t.join() 
                    print(self.last_log) 
                else:
                    # Log lỗi không tìm thấy skill (FAILURE)
                    log_message = f"[!] Không tìm thấy kỹ năng cho: '{command}'"
                    self.write_log(f"--- [ SKILL NOT FOUND: {command} ] ---")
                    print(log_message)

            except (KeyboardInterrupt, EOFError): self.stop_event.set(); break
        print("System Shutdown.")

if __name__ == "__main__":
    MiniOS_369_Lite().run()
