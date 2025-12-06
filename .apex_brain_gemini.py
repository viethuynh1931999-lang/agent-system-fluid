import json, os, sys, urllib.request, urllib.error, re, time
from datetime import datetime

# --- CONFIG ---
KEY_FILE = os.path.expanduser("~/.gemini_key")
LOG_FILE = os.path.expanduser("~/.apex_context.json")
DEBUG_LOG = os.path.expanduser("~/.apex_debug.log") # File log lỗi chi tiết
MAX_HISTORY = 50 # Giới hạn gửi đi

def log_debug(msg):
    """Ghi lỗi vào file log để debug mà không làm vỡ giao diện HUD"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(DEBUG_LOG, "a") as f:
        f.write(f"[{timestamp}] {msg}\n")

def get_api_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, 'r') as f: return f.read().strip()
    return None

def load_data():
    try:
        with open(LOG_FILE, 'r') as f: return json.load(f)
    except Exception: return {"history": [], "p_hits": 0, "p_total": 0}

def clean_json_response(text):
    """Làm sạch Markdown code blocks nếu Gemini trả về ```json ... ```"""
    match = re.search(r'```json\s*(.*?)\s*```', text, re.DOTALL)
    if match:
        return match.group(1)
    return text.strip()

def call_gemini(api_key, context_data):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"

    prompt = f"""
    ROLE: Terminal Assistant.
    CONTEXT: CWD: '{context_data['cwd']}', Last: '{context_data['last_cmd']}'.
    HISTORY: {json.dumps(context_data['history'])}
    TASK: Predict next command JSON.
    FORMAT: {{ \"cmd\": \"string\", \"hud\": {{ \"p_acc\": int, \"c_vec\": int, \"r_core\": int }} }}
    """

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"response_mime_type": "application/json"}
    }

    try:
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})

        with urllib.request.urlopen(req, timeout=4) as response:
            if response.getcode() != 200:
                log_debug(f"HTTP Error Code: {response.getcode()}")
                return None

            response_body = response.read().decode('utf-8')

            # 1. Parse Layer 1: API Response Wrapper
            try:
                result = json.loads(response_body)
            except json.JSONDecodeError as e:
                log_debug(f"Invalid API Response JSON: {str(e)} | Raw: {response_body[:50]}...")
                return None

            # 2. Safe Extraction Layer
            candidates = result.get('candidates', [])
            if not candidates:
                log_debug(f"No candidates returned. Safety block? Raw: {result}")
                return None

            parts = candidates[0].get('content', {}).get('parts', [])
            if not parts:
                log_debug("Empty content parts.")
                return None

            raw_text = parts[0].get('text', '')

            # 3. Clean & Parse Layer 2: Inner Content JSON
            clean_text = clean_json_response(raw_text)
            try:
                final_json = json.loads(clean_text)
                return final_json
            except json.JSONDecodeError as e:
                log_debug(f"Failed to parse inner JSON content: {str(e)} | Text: {clean_text}")
                return None

    except urllib.error.HTTPError as e:
        log_debug(f"HTTP Error: {e.code} - {e.reason}")
        return None
    except urllib.error.URLError as e:
        log_debug(f"Connection Error: {e.reason}")
        return None
    except Exception as e:
        log_debug(f"Unexpected Critical Error: {str(e)}")
        return None

def main():
    if len(sys.argv) < 4: return
    new_cmd = sys.argv[1].strip()
    try: exit_code = int(sys.argv[2])
    except ValueError: exit_code = 1
    cwd = sys.argv[3]
    api_key = get_api_key()

    data = load_data()

    # --- HISTORY (STRICT LIMIT) ---
    data["history"].append({"cmd": new_cmd, "cwd": cwd, "exit": exit_code})
    # Chỉ giữ đúng MAX_HISTORY để gửi đi, tránh quá tải token
    if len(data["history"]) > MAX_HISTORY:
        data["history"] = data["history"][-MAX_HISTORY:]

    # Fallback Values
    p_acc, c_vec, r_core = 50, 50, 100
    prediction = "analyzing..."

    # Call AI
    if api_key:
        context = {
            "cwd": cwd,
            "last_cmd": new_cmd,
            # Chỉ lấy lệnh để tiết kiệm bandwidth
            "history": [x['cmd'] for x in data["history"]],
        }

        ai_resp = call_gemini(api_key, context)

        if ai_resp:
            prediction = ai_resp.get('cmd', prediction)
            hud = ai_resp.get('hud', {})
            p_acc = hud.get('p_acc', p_acc)
            c_vec = hud.get('c_vec', c_vec)
            r_core = hud.get('r_core', r_core)
            # Log success
            # log_debug(f"Success: Predicted {prediction}")
        else:
            # Nếu AI fail, chạy thuật toán fallback đơn giản
            prediction = ".." if "cd" in new_cmd else "ls"

    # Save logic
    with open(LOG_FILE, 'w') as f: json.dump(data, f)

    # ALWAYS OUTPUT 4 VALUES for Bash
    print(f"{p_acc} {r_core} {c_vec} {prediction}")

if __name__ == "__main__":
    main()
