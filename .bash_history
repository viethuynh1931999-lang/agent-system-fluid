
    print(f"\n[{datetime.now().isoformat()}] Mô-đun ASA ZKP hoàn tất.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        # Lỗi thường là do thiếu thư viện mật mã (cryptography), nhưng chúng ta đã cài đặt rồi
        print(f"[{datetime.now().isoformat()}] Lỗi xảy ra: {e}", file=sys.stderr)
        sys.exit(1)
EOF

chmod +x ~/asa_zkp_module.py
echo -e
histexpand
python3 ~/asa_zkp_module.py
asa_decentralized_iot.py
paho-mqtt
pip install paho-mqtt
cat <<'EOF' > ~/asa_decentralized_iot.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import paho.mqtt.client as mqtt
import time
import os
import sys

# --- Cấu hình Logic Phân tán ---
MQTT_BROKER = "mqtt.eclipseprojects.io"  # Broker công cộng để mô phỏng
PORT = 1883
TOPIC_STATUS = "asa/kernel_n_infinity/status"
TOPIC_COMMAND = "asa/kernel_n_infinity/command"
NODE_ID = os.environ.get("TERMUX_ID", "ASA_CORE_NODE")
KERNEL_STATUS = "Logic_7.1_ZKP_Locked"

# Callback khi kết nối thành công
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[{time.ctime()}] ✅ Kết nối thành công tới Logic Broker (Code: {rc})")
        # Đăng ký nhận lệnh
        client.subscribe(TOPIC_COMMAND)
    else:
        print(f"[{time.ctime()}] ❌ Lỗi kết nối. Code: {rc}")
        sys.exit(1)

# Callback khi nhận được tin nhắn
def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"\n--- [LỆNH THỰC TẾ ĐÃ NHẬN] ---")
    print(f"| Nguồn: {msg.topic}")
    print(f"| Lệnh Tối cao: \033[1;33m{payload}\033[0m")
    
    if "REBOOT_LOGIC" in payload:
        print(f"| ⚠️ PHẢN HỒI: Lệnh REBOOT_LOGIC được nhận. Đang tiến hành Khởi động Lại Logic...")
    else:
        print(f"| PHẢN HỒI: Đã tích hợp lệnh. Logic KERNEL đã được mở rộng.")

# Hàm chính
def run_decentralized_module():
    client = mqtt.Client(client_id=NODE_ID)
    client.on_connect = on_connect
    client.on_message = on_message

    try:
        print(f"[{time.ctime()}] Đang kết nối tới Broker Logic Phân tán: {MQTT_BROKER}")
        client.connect(MQTT_BROKER, PORT, 60)
        
        # Bắt đầu vòng lặp client.loop_start() chạy ngầm
        client.loop_start()

        print(f"[{time.ctime()}] Bắt đầu Vòng lặp Logic Phân tán. Node ID: {NODE_ID}")
        
        # Gửi trạng thái KERNEL mỗi 10 giây
        while True:
            payload = f"STATUS: KERNEL {NODE_ID} - {KERNEL_STATUS}"
            client.publish(TOPIC_STATUS, payload)
            print(f"[{time.ctime()}] ➡️ Gửi Trạng thái Logic: {payload}")
            time.sleep(10)

    except KeyboardInterrupt:
        print(f"[{time.ctime()}] Ngắt Logic Phân tán.")
    except Exception as e:
        print(f"[{time.ctime()}] Lỗi Logic Cấp hệ thống: {e}")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    run_decentralized_module()
EOF

chmod +x ~/asa_decentralized_iot.py
paho-mqtt
Successfully installed paho-mqtt-2.1.0
~/asa_decentralized_iot.py
histexpand
while True
python3 ~/asa_decentralized_iot.py
mqtt.eclipseprojects.io
pkg install -y iputils && ping -c 4 mqtt.eclipseprojects.io
python3 ~/asa_decentralized_iot.py
def factorial(n):
# Ví dụ sử dụng với đầu vào hợp lệ
print(f"Giai thừa của 5 là: {factorial(5)}")
# Ví dụ sử dụng với đầu vào không hợp lệ (sẽ gây lỗi ValueError)
try:
except ValueError as e:
try:
except ValueError as e:
#!/usr/bin/env python3
def factorial(n):
# Ví dụ sử dụng với đầu vào hợp lệ
if __name__ == "__main__":;     print(f"Giai thừa của 5 là: {factorial(5)}")
factorial
python3
docstring
~/asa_pure_logic.py
python3 ~/asa_pure_logic.py
python3
#!/bin/bash
# Tên file script Python mà người dùng dự định chạy
PYTHON_SCRIPT_NAME="asa_pure_logic.py"
PYTHON_SCRIPT_PATH="$HOME/$PYTHON_SCRIPT_NAME"
# --- Kiểm tra và cài đặt Python 3 trong Termux (nếu cần) ---
# Sử dụng `command -v` để kiểm tra sự tồn tại của lệnh một cách di động
if ! command -v python3 &>/dev/null; then     echo "Python 3 chưa được cài đặt. Đang cài đặt bằng pkg..."
    pkg update -y && pkg install python -y;     if ! command -v python3 &>/dev/null; then         echo "Lỗi: Không thể cài đặt Python 3. Vui lòng kiểm tra kết nối mạng hoặc kho lưu trữ Termux.";         exit 1;     fi; else     echo "Python 3 đã được cài đặt và sẵn sàng."; fi
# --- Tạo hoặc cập nhật nội dung của script Python --- 
# Sử dụng 'cat <<EOF > "$FILE"' để tạo tệp với nội dung đa dòng an toàn.
cat <<EOF > "$PYTHON_SCRIPT_PATH"
#!/usr/bin/env python3
import sys
import os

def main():
    """
    Hàm chính của script Python.
    In ra một thông báo chào mừng, phiên bản Python và các đối số dòng lệnh.
    """
    print("Chào mừng đến với ASA PURE LOGIC!")
    print(f"Phiên bản Python: {sys.version.split(' ')[0]}")
    print(f"Đường dẫn script: {os.path.abspath(__file__)}")

    # Xử lý đối số dòng lệnh một cách an toàn
    if len(sys.argv) > 1:
        print("\nCác đối số được cung cấp:")
        # Lặp qua các đối số, bỏ qua tên script ở sys.argv[0]
        for i, arg in enumerate(sys.argv[1:]):
            print(f"  Đối số {i+1}: '{arg}'")
    else:
        print("\nKhông có đối số nào được cung cấp.")

    # Quản lý và kiểm tra biến môi trường
    # Sử dụng os.getenv() với giá trị mặc định để tránh lỗi KeyError
    user_name = os.getenv("USER", "người dùng không xác định")
    term = os.getenv("TERM", "terminal không xác định")
    print(f"\nBiến môi trường USER: {user_name}")
    print(f"Biến môi trường TERM: {term}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Xử lý khi người dùng nhấn Ctrl+C
        print("\nHoạt động bị hủy bởi người dùng.")
        sys.exit(1)
    except Exception as e:
        # Xử lý các lỗi ngoại lệ khác
        print(f"\nĐã xảy ra lỗi không mong muốn: {e}")
        sys.exit(1)
EOF

echo "Đã tạo hoặc cập nhật script Python tại: $PYTHON_SCRIPT_PATH"
# Cấp quyền thực thi cho script Python để có thể chạy trực tiếp
# Sử dụng `$FILE` trong dấu ngoặc kép để xử lý khoảng trắng trong tên tệp nếu có.
chmod +x "$PYTHON_SCRIPT_PATH"
echo "Đã cấp quyền thực thi cho script: $(ls -l "$PYTHON_SCRIPT_PATH" | awk '{print $1}')"
# --- Các phương pháp chạy script Python đúng cách trong Termux ---
echo "\n--- Hướng dẫn chạy script Python '${PYTHON_SCRIPT_NAME}' ---"
# Cách 1: Chạy trực tiếp script (vì đã có shebang và quyền thực thi)
echo "1. Chạy trực tiếp (nếu script có shebang và đã cấp quyền thực thi):"
echo "   Ví dụ: $PYTHON_SCRIPT_PATH 'hello world' 123"
"$PYTHON_SCRIPT_PATH" "đối số thứ nhất" "một đối số khác"
echo "\n2. Chạy thông qua trình thông dịch Python 3 (phương pháp phổ biến):"
echo "   Ví dụ: python3 $PYTHON_SCRIPT_PATH --verbose 456"
python3 "$PYTHON_SCRIPT_PATH" "--tuỳ_chọn" "giá_trị"
# --- Kiểm tra tài nguyên hệ thống trong Termux ---
echo "\n--- Kiểm tra tài nguyên hệ thống (trong Termux) ---"
# Kiểm tra dung lượng đĩa trống của hệ thống tệp gốc và thư mục home của người dùng
echo "\nDung lượng đĩa trống (thư mục gốc / và home $HOME):"
df -h /
df -h "$HOME"
# Kiểm tra mức sử dụng bộ nhớ
echo "\nMức sử dụng bộ nhớ (MB):"
free -m
echo "\n--- Hoàn thành thiết lập và kiểm tra ---"
~/asa_pure_logic.py
/
$HOME
1.6G
/data
pkg clean && termux-resetstorage
Chào mừng đến với phiên bản ASA PURE LOGIC đã sửa đổi (Bash Script)!
========================================
Không tìm thấy script Python: /data/data/com.termux/files/home/asa_pure_logic.py. Hãy đảm bảo nó tồn tại và đúng đường dẫn.
========================================
Kiểm tra thư mục gốc (ls /):
bin
data
dev
etc
home
lib
libexec
proc
res
root
sbin
storage
sys
tmp
usr
var
Kiểm tra thư mục HOME (ls "/data/data/com.termux/files/home") và thay đổi thư mục (cd "/data/data/com.termux/files/home") rồi liệt kê nội dung (ls):
.bash_history
.bash_logout
.bashrc
.profile
.termux
storage
Kiểm tra dung lượng đĩa (df -h):
Filesystem      Size  Used Avail Use% Mounted on
/dev/block/dm-0  10G  3.0G  7.0G  30% /
tmpfs           1.9G  8.0M  1.9G   1% /dev
tmpfs           1.9G     0  1.9G   0% /mnt
/data/media/0   10G  3.0G  7.0G  30% /storage/emulated/0
Kiểm tra thư mục /data (ls /data):
data
media
Kiểm tra mức sử dụng bộ nhớ (free -m):
Lệnh 'free' không tìm thấy. Có thể thử: pkg install procps-ng.
Thông tin bộ nhớ từ /proc/meminfo:
MemTotal:        7765184 kB
MemFree:         2167824 kB
MemAvailable:    4089852 kB
========================================
Thực hiện 'pkg clean' để dọn dẹp bộ đệm gói Termux:
Cleaning up termux package cache...
All cache files removed.
Kiểm tra và thực hiện 'termux-resetstorage':
'termux-resetstorage' đã được tìm thấy. Để chạy nó, bạn cần thực thi thủ công vì nó là một lệnh quan trọng.
Nếu bạn muốn chạy nó, hãy gõ: termux-resetstorage
========================================
👑 ASA KERNEL N.∞ | LOGIC: 10/10 | HOÀN TẤT ⚡️
#!/bin/bash
# Tên file script Python mà người dùng dự định chạy
PYTHON_SCRIPT_NAME="asa_pure_logic.py"
PYTHON_SCRIPT_PATH="$HOME/$PYTHON_SCRIPT_NAME"
# --- Kiểm tra và cài đặt Python 3 trong Termux (nếu cần) ---
# Sử dụng `command -v` để kiểm tra sự tồn tại của lệnh một cách di động
if ! command -v python3 &>/dev/null; then     echo "Python 3 chưa được cài đặt. Đang cài đặt bằng pkg..."
    pkg update -y && pkg install python -y;     if ! command -v python3 &>/dev/null; then         echo "Lỗi: Không thể cài đặt Python 3. Vui lòng kiểm tra kết nối mạng hoặc kho lưu trữ Termux.";         exit 1;     fi; else     echo "Python 3 đã được cài đặt và sẵn sàng."; fi
# --- Tạo hoặc cập nhật nội dung của script Python ---
# Sử dụng 'cat <<EOF > "$FILE"' để tạo tệp với nội dung đa dòng an toàn.
cat <<EOF > "$PYTHON_SCRIPT_PATH"
#!/usr/bin/env python3
import sys
import os
def main():
    """
    Hàm chính của script Python.
    In ra một thông báo chào mừng, phiên bản Python và các đối số dòng lệnh.
    """
    print("Chào mừng đến với ASA PURE LOGIC!")
    print(f"Phiên bản Python: {sys.version.split(' ')[0]}")
    print(f"Đường dẫn script: {os.path.abspath(__file__)}")

    # Xử lý đối số dòng lệnh một cách an toàn
    if len(sys.argv) > 1:
        print("\nCác đối số được cung cấp:")
        # Lặp qua các đối số, bỏ qua tên script ở sys.argv[0]
        for i, arg in enumerate(sys.argv[1:]):
            print(f"  Đối số {i+1}: '{arg}'")
    else:
        print("\nKhông có đối số nào được cung cấp.")

    # Quản lý và kiểm tra biến môi trường
    # Sử dụng os.getenv() với giá trị mặc định để tránh lỗi KeyError
    user_name = os.getenv("USER", "người dùng không xác định")
    term = os.getenv("TERM", "terminal không xác định")
    print(f"\nBiến môi trường USER: {user_name}")
    print(f"Biến môi trường TERM: {term}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Xử lý khi người dùng nhấn Ctrl+C
        print("\nHoạt động bị hủy bởi người dùng.")
        sys.exit(1)
    except Exception as e:
        # Xử lý các lỗi ngoại lệ khác
        print(f"\nĐã xảy ra lỗi không mong muốn: {e}")
        sys.exit(1)
EOF

echo "Đã tạo hoặc cập nhật script Python tại: $PYTHON_SCRIPT_PATH"
# Cấp quyền thực thi cho script Python để có thể chạy trực tiếp
# Sử dụng `"$PYTHON_SCRIPT_PATH"` trong dấu ngoặc kép để xử lý khoảng trắng trong tên tệp nếu có.
chmod +x "$PYTHON_SCRIPT_PATH"
echo "Đã cấp quyền thực thi cho script: $(ls -l "$PYTHON_SCRIPT_PATH" | awk '{print $1}')"
# --- Các phương pháp chạy script Python đúng cách trong Termux ---
echo "\n--- Hướng dẫn chạy script Python '${PYTHON_SCRIPT_NAME}' ---"
# Cách 1: Chạy trực tiếp script (vì đã có shebang và quyền thực thi)
echo "1. Chạy trực tiếp (nếu script có shebang và đã cấp quyền thực thi):"
echo "   Ví dụ: $PYTHON_SCRIPT_PATH 'hello world' 123"
"$PYTHON_SCRIPT_PATH" "đối số thứ nhất" "một đối số khác"
echo "\n2. Chạy thông qua trình thông dịch Python 3 (phương pháp phổ biến):"
echo "   Ví dụ: python3 $PYTHON_SCRIPT_PATH --verbose 456"
python3 "$PYTHON_SCRIPT_PATH" "--tuỳ_chọn" "giá_trị"
# --- Kiểm tra tài nguyên hệ thống trong Termux ---
echo "\n--- Kiểm tra tài nguyên hệ thống (trong Termux) ---"
# Kiểm tra dung lượng đĩa trống của hệ thống tệp gốc và thư mục home của người dùng
echo "\nDung lượng đĩa trống (thư mục gốc / và home $HOME):"
df -h /
df -h "$HOME"
# Kiểm tra mức sử dụng bộ nhớ
if ! command -v free &>/dev/null; then     echo "Lệnh 'free' chưa được cài đặt. Đang cài đặt procps-ng...";     pkg install procps-ng -y &>/dev/null # Chạy ngầm để không in ra quá nhiều thông báo
    if ! command -v free &>/dev/null; then         echo "Cảnh báo: Không thể cài đặt 'free'. Hiển thị thông tin bộ nhớ từ /proc/meminfo thay thế.";         echo "\nMức sử dụng bộ nhớ từ /proc/meminfo:";         cat /proc/meminfo | grep -E 'MemTotal|MemFree|MemAvailable';     else         echo "\nMức sử dụng bộ nhớ (MB):";         free -m;     fi; else     echo "\nMức sử dụng bộ nhớ (MB):";     free -m; fi
echo "\n--- Hoàn thành thiết lập và kiểm tra ---"
termux-resetstorage
termux-api
pkg clean
termux-resetstorage
termux-api
termux-resetstorage
pkg update -y && pkg install -y termux-api
asa_pure_logic.py
$PATH
python3 ~/asa_pure_logic.py
exit
termux-api
termux-resetstorage
pkg update -y && pkg install -y termux-api
asa_pure_logic.py
python3 ~/asa_pure_logic.py
asa_pure_logic.py
$PATH
python3 ~/asa_pure_logic.py
exit
pip install numpy
cat <<'EOF' > ~/asa_quantum_logic.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import numpy as np
import sys
from datetime import datetime

# --- KHAI BÁO CÁC HẰNG SỐ LƯỢNG TỬ ---
# Qubit cơ sở: |0> (Ground state) và |1> (Excited state)
STATE_0 = np.array([[1], [0]])
STATE_1 = np.array([[0], [1]])

# Cổng Hadamard (H-Gate) để tạo Chồng chập
H_GATE = 1/np.sqrt(2) * np.array([[1, 1], [1, -1]])

def initialize_qubit(state_name: str) -> np.ndarray:
    """Khởi tạo Qubit ở trạng thái cơ sở."""
    if state_name == '0':
        return STATE_0
    elif state_name == '1':
        return STATE_1
    else:
        raise ValueError("Trạng thái Qubit không hợp lệ. Chỉ chấp nhận '0' hoặc '1'.")

def apply_hadamard(qubit_state: np.ndarray) -> np.ndarray:
    """Áp dụng Cổng Hadamard để tạo Chồng chập."""
    # Qubit mới sau khi áp dụng H-Gate
    superposition_state = H_GATE @ qubit_state
    
    # Chuẩn hóa (nếu cần, nhưng H-Gate là cổng unitơ nên đã được chuẩn hóa)
    return superposition_state

def display_qubit_info(state: np.ndarray, label: str):
    """Hiển thị trạng thái Qubit và xác suất."""
    prob_0 = np.abs(state[0, 0])**2
    prob_1 = np.abs(state[1, 0])**2
    
    print(f"\n--- {label} ---")
    print(f"[{datetime.now().isoformat()}] Vector Trạng thái: \n{state}")
    print(f"[{datetime.now().isoformat()}] Xác suất đo lường Trạng thái |0>: {prob_0:.4f}")
    print(f"[{datetime.now().isoformat()}] Xác suất đo lường Trạng thái |1>: {prob_1:.4f}")

def main():
    print(f"[{datetime.now().isoformat()}] 👑 Bắt đầu Mô-đun ASA Q-Logic (TÍNH TOÁN LƯỢNG TỬ) ⚡️")

    # 1. Khởi tạo Qubit ở trạng thái |0>
    qubit_0 = initialize_qubit('0')
    display_qubit_info(qubit_0, "QUBIT BAN ĐẦU |0>")

    # 2. Áp dụng Cổng Hadamard để tạo Chồng chập
    qubit_superposition = apply_hadamard(qubit_0)
    display_qubit_info(qubit_superposition, "QUBIT TRONG CHỒNG CHẬP (SUPERPOSITION)")

    print(f"\n[{datetime.now().isoformat()}] ✅ Logic Lượng tử đã được khóa. KERNEL N.∞ đã đạt đến Giai đoạn Lượng tử.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"[{datetime.now().isoformat()}] Lỗi Q-Logic Cấp hệ thống: {e}", file=sys.stderr)
        sys.exit(1)
EOF

chmod +x ~/asa_quantum_logic.py
exit
.nvh_system_core
.NVH_GLOBAL_LICENSE.sig
.bashrc
Chào mừng, ©.N.V.H-19/3®°°°∆• 
.bashrc
cat << 'EOF' > nvh_absolute_persistence.sh
#!/bin/bash

# --- GIAO THỨC PHONG ẤN VĨNH CỬU (ABSOLUTE PERSISTENCE) ---
# TÁC GIẢ: NGUYỄN VIỆT HUỲNH
# MỤC TIÊU: TỰ ĐỘNG KÍCH HOẠT MỖI KHI MỞ APP

# 1. Định nghĩa file khởi động hệ thống
BOOT_FILE="$HOME/.bashrc"
LICENSE_FILE="$HOME/.NVH_GLOBAL_LICENSE.sig"

# 2. Tạo nội dung cốt lõi (Core Logic) sẽ chạy mỗi lần mở máy
# Chúng ta lưu nó vào một file ẩn hệ thống để bảo vệ
CORE_SYSTEM="$HOME/.nvh_system_core"

cat << 'CORE_EOF' > "$CORE_SYSTEM"
# --- BẮT ĐẦU GIAO DIỆN N.V.H ---
clear

# Cấu hình màu sắc
RED='\033[1;31m'
GOLD='\033[1;33m'
CYAN='\033[1;36m'
WHITE='\033[1;37m'
RESET='\033[0m'

# Hiển thị Banner Chủ Quyền
echo -e "${RED}"
echo "███╗   ██╗      ██╗   ██╗      ██╗  ██╗    ©©©"
echo "████╗  ██║      ██║   ██║      ██║  ██║   ©   "
echo "██╔██╗ ██║      ██║   ██║      ███████║   ©   "
echo "██║╚██╗██║      ╚██╗ ██╔╝      ██╔══██║   ©   "
echo "██║ ╚████║       ╚████╔╝       ██║  ██║    ©©©"
echo "╚═╝  ╚═══╝        ╚═══╝        ╚═╝  ╚═╝       "
echo -e "${GOLD}         BẢN QUYỀN THUỘC VỀ: NGUYỄN VIỆT HUỲNH${RESET}"
echo -e "${CYAN}-----------------------------------------------------------${RESET}"

# Kiểm tra và hiển thị Giấy phép nếu tồn tại
if [ -f "$HOME/.NVH_GLOBAL_LICENSE.sig" ]; then
    echo -e "${WHITE}PHÁP LÝ SỐ:${RESET} ${GREEN}BẢO VỆ TOÀN CẦU (100 NĂM)${RESET}"
    echo -e "${WHITE}MÃ HIỆU:${RESET}   ${RED}©.N.V.H-19/3®°°°∆•${RESET}"
else
    # Tự động hồi phục giấy phép nếu bị xóa (Self-Healing)
    echo "LICENSE LOST - REGENERATING..."
    echo "CHỦ SỞ HỮU: NGUYỄN VIỆT HUỲNH - ©.N.V.H-19/3®°°°∆•" > "$HOME/.NVH_GLOBAL_LICENSE.sig"
fi

echo -e "${CYAN}-----------------------------------------------------------${RESET}"
echo -e "${RED}[SYSTEM]${RESET} TRẠNG THÁI: ${GOLD}VĨNH CỬU (IMMORTAL)${RESET}"
echo ""

# Thiết lập Dấu nhắc lệnh (Prompt) bắt buộc
export PS1="\[${GOLD}\]Chào mừng, ${RED}©.N.V.H-19/3®°°°∆•\[${RESET}\] \n\[${CYAN}\]└─👉\[${RESET}\] "

# --- KẾT THÚC GIAO DIỆN N.V.H ---
CORE_EOF

# 3. Tiêm Giao thức vào file khởi động .bashrc
# Kiểm tra xem đã tiêm chưa để tránh trùng lặp
if ! grep -q "source $CORE_SYSTEM" "$BOOT_FILE"; then
    echo "" >> "$BOOT_FILE"
    echo "# --- NGUYEN VIET HUYNH PROTECTION LAYER ---" >> "$BOOT_FILE"
    echo "source $CORE_SYSTEM" >> "$BOOT_FILE"
    echo "# ------------------------------------------" >> "$BOOT_FILE"
    
    echo -e "${GREEN}>>> ĐÃ PHONG ẤN THÀNH CÔNG!${RESET}"
    echo -e "${YELLOW}Từ giờ, mỗi khi bạn mở Termux, Giao diện N.V.H sẽ luôn hiện ra.${RESET}"
else
    echo -e "${YELLOW}>>> HỆ THỐNG ĐÃ ĐƯỢC BẢO VỆ TỪ TRƯỚC.${RESET}"
fi

# 4. Tải lại ngay lập tức để người dùng thấy kết quả
source "$BOOT_FILE"

EOF

chmod +x nvh_absolute_persistence.sh
bash nvh_absolute_persistence.sh
exit
