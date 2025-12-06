import json
import os
import sys
import collections

# --- CONFIGURATION ---
LOG_FILE = os.path.expanduser("~/.apex_context.json")
MAX_HISTORY = 100 # Hằng số giới hạn bộ nhớ

def load_data():
    if not os.path.exists(LOG_FILE):
        return {"history": [], "last_prediction": "", "p_hits": 0, "p_total": 0}
    try:
        with open(LOG_FILE, 'r') as f:
            return json.load(f)
    except Exception: # Bắt lỗi file hỏng hoặc JSON sai định dạng an toàn hơn
        return {"history": [], "last_prediction": "", "p_hits": 0, "p_total": 0}

def save_data(data):
    # Lưu xuống đĩa (Dữ liệu đã được cắt gọn trong hàm main)
    with open(LOG_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def predict_next_command(history, current_cmd):
    # Sử dụng history đã được cắt gọn (nhất quán với MAX_HISTORY)
    next_cmds = []
    # Duyệt qua lịch sử để tìm mẫu
    for i in range(len(history) - 1):
        if history[i]['cmd'] == current_cmd:
            next_cmds.append(history[i+1]['cmd'])

    if next_cmds:
        return collections.Counter(next_cmds).most_common(1)[0][0]

    # Fallback thông minh hơn dựa trên ngữ cảnh thư mục
    if "cd" in current_cmd: return "ls -F"
    if "git" in current_cmd: return "git status"
    if "pip" in current_cmd: return "pip list"
    return "clear"

def main():
    # 1. INPUT HANDLING
    if len(sys.argv) < 4: return
    new_cmd = sys.argv[1].strip()

    try:
        exit_code = int(sys.argv[2])
    except ValueError:
        exit_code = 1
    cwd = sys.argv[3]

    data = load_data()

    # 2. METRIC: P-ACC (PREDICTION ACCURACY)
    # Tính toán TRƯỚC khi cập nhật lịch sử mới
    if data.get("last_prediction"):
        data["p_total"] += 1
        # Logic mờ (Fuzzy logic): Chấp nhận lệnh chứa trong nhau
        pred = data["last_prediction"]
        if new_cmd == pred or (len(new_cmd) > 2 and new_cmd in pred) or (len(pred) > 2 and pred in new_cmd):
            data["p_hits"] += 1

    p_acc = int((data["p_hits"] / data["p_total"] * 100)) if data["p_total"] > 0 else 0

    # 3. UPDATE & TRIM HISTORY (CORE FIX)
    # Thêm lệnh mới vào
    data["history"].append({"cmd": new_cmd, "cwd": cwd, "exit": exit_code})

    # Cắt gọn ngay lập tức để đảm bảo tính nhất quán cho các bước sau
    # Chỉ giữ lại MAX_HISTORY phần tử cuối cùng
    if len(data["history"]) > MAX_HISTORY:
        data["history"] = data["history"][-MAX_HISTORY:]

    # Biến tham chiếu local cho gọn
    recent_history = data["history"]

    # 4. METRIC: R-CORE (RELIABILITY SCORE)
    # Tính trên tập dữ liệu đã cắt gọn (Strictly Last N items)
    success_count = sum(1 for x in recent_history if x['exit'] == 0)
    total_items = len(recent_history)
    r_core = int((success_count / total_items) * 100) if total_items > 0 else 100

    # 5. METRIC: C-VEC (CONTEXT VECTOR SATURATION)
    # Tính mức độ "đầy" của bộ nhớ dựa trên MAX_HISTORY
    c_vec = int((total_items / MAX_HISTORY) * 100)

    # 6. AI PREDICTION
    prediction = predict_next_command(recent_history, new_cmd)
    data["last_prediction"] = prediction

    # --- DISPLAY ONLY ---:: ASA KERNEL: ONLINE ::
    #print(f":: AI PREDICT: deploy? ::")
    #print(f":: MEMORY: OPTIMIZED ::")
    # Lưu lại để tính P-ACC ở lần gọi tiếp theo
    data["last_prediction"] = prediction

    # 7. SAVE & OUTPUT
    save_data(data)

    # Output chuẩn cho Bash Script đọc (Space separated)
    print(f"{p_acc} {r_core} {c_vec} {prediction}")

if __name__ == "__main__":
    main()
