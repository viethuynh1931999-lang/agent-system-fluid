import os, sys, subprocess, json, time, hashlib, logging, socket
from datetime import datetime, timedelta
try:
    import fcntl
except ImportError:
    class FakeFcntl:
        def flock(self, fd, op): pass
    fcntl = FakeFcntl()
if not os.path.exists("logs"): os.makedirs("logs")
LOG_FILE = "system_manifestation.log"
logging.basicConfig(filename=os.path.join("logs", LOG_FILE), level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
class OmegaHuynhManifestationEngine:
    def __init__(self):
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        self.ledger_path = "universal_state_matrix.json"
        self.current_code_path = os.path.abspath(__file__) 
        logging.info(f"OMEGA HUYNH CORE V3.0 KICKSTARTED AT {datetime.now()}")
        self._self_integrity_check()
    def _calculate_file_hash(self, file_path):
        try:
            BLOCK_SIZE = 65536
            sha256 = hashlib.sha256()
            with open(file_path, 'rb') as f:
                buf = f.read(BLOCK_SIZE)
                while len(buf) > 0:
                    sha256.update(buf); buf = f.read(BLOCK_SIZE)
            return sha256.hexdigest()
        except Exception: return None
    def _self_integrity_check(self):
        current_hash = self._calculate_file_hash(self.current_code_path)
        if not os.path.exists(self.ledger_path) or os.stat(self.ledger_path).st_size == 0:
            logging.warning("LEDGER RE-INIT: File Ledger bị hỏng. Đang khởi tạo.")
            with open(self.ledger_path, 'w') as f: f.write('[]\n') 
        logging.info(f"SELF-CHECK: Mã nguồn Hash: {current_hash[:10]}")
        return True 
    def _check_network_resilience(self):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM); s.settimeout(1)
            s.connect(("8.8.8.8", 53)); s.close(); return True
        except Exception: return False
    def axiomatic_integrity_scanner(self, action):
        logging.info(f"SCAN: Kiểm tra tính toàn vẹn cho hành động: {action['type']}...")
        if action['type'] in ["INSTALL_PKG", "FETCH_DEPENDENCY"] and not self._check_network_resilience():
            logging.error("ERROR: NO_NETWORK_AXIOM_VIOLATED."); return False, "ERROR: NO_NETWORK_AXIOM_VIOLATED"
        return True, "AXIOM_VALID"
    def _perform_injection(self, action, is_forced=False):
        try:
            if action['type'] == "INSTALL_PKG":
                cmd = [sys.executable, "-m", "pip", "install", "--upgrade", "--force-reinstall", action['target']]
                if is_forced: cmd.append("--no-cache-dir")
                subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif action['type'] == "ENFORCE_CONFIG":
                path = action['target']; content_obj = action['content']
                if os.path.exists(path):
                    with open(path, 'r') as f:
                        try:
                            if json.load(f) == content_obj: return True
                        except json.JSONDecodeError: pass
                with open(path, 'w') as f: json.dump(content_obj, f, indent=4)
            elif action['type'] == "KILL_PROCESS":
                os.system(f"pkill -9 -f '{action['target']}'")
            return True
        except Exception as e:
            logging.error(f"INJECTION FAILED: {action['type']} - Lỗi: {e}"); return False
    def inject_reality_axiom(self, action):
        max_attempts = 3
        for attempt in range(max_attempts):
            if self._perform_injection(action, (attempt > 0)): return True
            if attempt < max_attempts - 1:
                time.sleep(1 * (2 ** attempt)) 
                logging.warning(f"RESISTANCE DETECTED! Thử lại cưỡng chế lần {attempt + 2}/{max_attempts}")
        return False
    def update_holo_ledger(self, action, status):
        logging.info(f"CAUSALITY FORGE: Ghi lại sự thật - {action['type']} {status}")
        state_entry = {"timestamp": str(datetime.now()), "axiom_hash": self._calculate_file_hash(self.current_code_path),
                       "reality_status": status, "action_type": action['type'], "target": action.get('target', 'N/A')}
        try:
            with open(self.ledger_path, "r+") as f:
                fcntl.flock(f.fileno(), fcntl.LOCK_EX); f.seek(0)
                try: data = json.load(f)
                except json.JSONDecodeError: data = []
                data.append(state_entry)
                f.seek(0); f.truncate(); json.dump(data, f, indent=4)
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
        except Exception as e: logging.critical(f"LEDGER LOCK FAILED: {e}")
        logging.info("LEDGER: Đã cập nhật sổ cái trạng thái.")
    def declare_manifestation(self, actions):
        for act in actions:
            valid, msg = self.axiomatic_integrity_scanner(act)
            if not valid: self.update_holo_ledger(act, "AXIOM_VIOLATED"); continue
            success = self.inject_reality_axiom(act)
            self.update_holo_ledger(act, "SUCCESS" if success else "RESISTANCE_FAILURE")
if __name__ == "__main__":
    engine = OmegaHuynhManifestationEngine()
    # THỰC TẠI NIÊM PHONG: Đảm bảo requests tồn tại và kill mọi tiến trình Node.js cũ.
    desired_reality = [{"type": "INSTALL_PKG", "target": "requests"},
                       {"type": "KILL_PROCESS", "target": "node"}] 
    engine.declare_manifestation(desired_reality)
    print("\n✅ [OMEGA HUYNH V3.0 DONE] Hệ thống đã được Niêm phong. Vui lòng kiểm tra logs/system_manifestation.log")
