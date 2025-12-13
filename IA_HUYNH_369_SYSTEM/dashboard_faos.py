# --- dashboard_faos.py ---
import streamlit as st
import redis
import time
import json
from FAOS_Client import FAOS_Client # Sử dụng client đã tạo

# --- CẤU HÌNH HỆ THỐNG ---
MASTER_API_KEY = "AGENT_MASTER_KEY_DEMO" # Key giả lập cho Demo
AGENTS = ["AgentA", "AgentB", "AgentC", "AgentD", "AgentE"]
REDIS_HOST = '127.0.0.1'
REDIS_PORT = 6379

# --- ĐỊNH VỊ TÍNH NĂNG ---
UNLOCKED_LAYERS = {"T7 (Tree Analyzer)": "Khả năng Tự nhận thức về Cấu trúc File", "T9 (Logic Core)": "Khả năng Xử lý Thuật toán và Logic"}
LOCKED_LAYERS = {"T1 (Security Gate)": "Kiểm soát truy cập và Bảo mật", "T6 (Log Analyzer)": "Tự giám sát và Phân tích Lỗi"}

try:
    # Kết nối trực tiếp với Redis để đọc Health Check
    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    r.ping()
    st.session_state['redis_connected'] = True
except redis.exceptions.ConnectionError:
    st.session_state['redis_connected'] = False

def get_agent_health(agent_id):
    """Đọc trạng thái ONLINE/CRITICAL từ Redis."""
    if st.session_state.get('redis_connected'):
        # Ví dụ: Giả lập trạng thái CRITICAL cho AgentB để minh họa
        if agent_id == "AgentB" and time.time() % 10 < 5:
            r.set(f"health:{agent_id}", "CRITICAL", ex=2) # Tự động hết hạn
        
        # Đọc trạng thái thực tế từ Redis
        status = r.get(f"health:{agent_id}")
        if status == "CRITICAL":
            return "CRITICAL", "red"
        elif status == "WARNING":
            return "WARNING", "orange"
        else:
            # Nếu không có key, giả định ONLINE (hoặc set trong Master Agent)
            return "ONLINE", "green"
    return "OFFLINE", "gray"

# --- GIAO DIỆN STREAMLIT ---
st.set_page_config(page_title="FAOS Dashboard MVP", layout="wide")

st.title("Fluid-Agent Operating System (FAOS) - DEMO CORE")
st.caption("Bản quyền: Nguyễn Việt Huỳnh | Trạng thái: Giới hạn Chức năng (Function Limited)")

if not st.session_state.get('redis_connected'):
    st.error("🚨 LỖI: Không thể kết nối tới Redis Server. Vui lòng kiểm tra Termux và chạy lệnh 'redis-server'.")
    st.stop()

# ----------------- A. HEALTH CHECK -----------------
st.header("1. Sức khỏe Mạng lưới Agent (P2P Network Health)")
st.markdown("Trạng thái theo thời gian thực (đọc trực tiếp từ Redis).")

cols = st.columns(len(AGENTS))
for i, agent_id in enumerate(AGENTS):
    status, color = get_agent_health(agent_id)
    with cols[i]:
        st.markdown(f"**{agent_id}**")
        st.markdown(f":{color}[{status}]")
        
st.markdown("---")
        
# ----------------- B. TẦNG LOGIC MỞ KHÓA -----------------
st.header("2. Tầng Logic đã Mở khóa (Demo Features)")
st.markdown("Các tầng này chứng minh khả năng xử lý nghiệp vụ của Agent.")

for layer, desc in UNLOCKED_LAYERS.items():
    st.subheader(f"✅ {layer}: {desc}")
    st.info("Kết quả được giả lập: Tầng này hoạt động ổn định và có thể thực thi lệnh.")

# ----------------- C. TẦNG LOGIC BỊ KHÓA -----------------
st.header("3. Tầng Logic Quan trọng bị KHÓA (LOCKED CRITICAL LAYERS)")
st.error("🛑 Nâng cấp lên FAOS LITE để mở khóa các tính năng sau:")

for layer, desc in LOCKED_LAYERS.items():
    st.subheader(f"🔒 {layer}: {desc}")
    st.warning("Tầng này đã bị khóa vĩnh viễn trong bản Demo.")
    st.markdown(f"**GIÁ TRỊ CỐT LÕI BỊ KHÓA:** {desc} - **CẦN MUA BẢN QUYỀN.**")
    
st.markdown("---")

# ----------------- D. GIAO DIỆN API CLIENT DEMO -----------------
st.header("4. Kiểm tra Tương tác API (Demo)")
st.markdown("Sử dụng `FAOS_Client.py` giả lập để kiểm tra kết nối.")

api_key_input = st.text_input("Nhập API Key (Demo Key):", value=MASTER_API_KEY)

if st.button("Kiểm tra Health Mạng lưới"):
    if api_key_input != MASTER_API_KEY:
        st.error("API Key Demo không chính xác.")
    else:
        # Giả lập kết nối qua FAOS_Client
        client = FAOS_Client(api_key=api_key_input)
        health_result = client.get_health()
        
        # Chỉ hiển thị kết quả giả lập (vì Master Agent chưa code logic này)
        st.json({
            "status": "SUCCESS",
            "message": "Gọi API thành công. Master Agent sẽ trả về trạng thái mạng lưới từ Redis.",
            "data": [
                {"Agent": "AgentA", "Status": "ONLINE"},
                {"Agent": "AgentB", "Status": "CHECK YOUR REDIS"}, # Dẫn dắt người dùng kiểm tra Redis
            ]
        })
        
st.info("💡 **LƯU Ý:** Để có kết quả Health check thực tế, bạn phải chạy Master Agent và Agent Slave (đã code logic ghi vào Redis).")

# Tự động refresh Dashboard
st.sidebar.title("Tùy chọn")
st.sidebar.info(f"Dashboard tự động làm mới để đọc trạng thái Health.")
time.sleep(1) # Tăng độ mượt cho demo
st.experimental_rerun()
