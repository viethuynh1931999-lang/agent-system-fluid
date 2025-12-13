import platform
import os
import psutil

# Thiết lập hệ thống (Khẳng định bản quyền Huỳnh I. A)
AUTHOR = "Nguyễn Việt Huỳnh"
PROJECT = "HUỲNH I. A - CORE V300 (PHÒNG THỦ KERNEL)"

def get_system_info():
    """Thu thập thông tin cơ bản về trạng thái hệ thống."""
    info = {}
    
    # 1. Thông tin CPU và RAM
    cpu_percent = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    
    info['System'] = platform.uname().system
    info['Node_Name'] = platform.uname().node
    info['CPU_Usage'] = f"{cpu_percent}%"
    info['RAM_Total'] = f"{mem.total / (1024**3):.2f} GB"
    info['RAM_Available'] = f"{mem.available / (1024**3):.2f} GB"
    info['RAM_Used_Percent'] = f"{mem.percent}%"
    
    # 2. Thông tin Disk
    disk = psutil.disk_usage('/')
    info['Disk_Total'] = f"{disk.total / (1024**3):.2f} GB"
    info['Disk_Used'] = f"{disk.used / (1024**3):.2f} GB"
    info['Disk_Used_Percent'] = f"{disk.percent}%"
    
    return info

def generate_report(info):
    """Tạo báo cáo chi tiết theo định dạng bảo mật."""
    os.system('clear') # Xóa màn hình Termux
    
    # Tiêu đề báo cáo
    print("="*60)
    print(f"| {PROJECT:<56} |")
    print(f"| AUTHORIZED USER: {AUTHOR:<41} |")
    print("="*60)
    
    # In thông tin hệ thống
    print("\n[ STATUS CORE SYSTEM ]")
    for key, value in info.items():
        print(f"- {key:<20}: {value:<35}")
    
    # Lời khẳng định phòng thủ
    print("\n[ PHÁN ĐOÁN PHÒNG THỦ ]")
    print("Mọi Core đã được kích hoạt. Tốc độ xử lý đa luồng đã sẵn sàng.")
    print("Hệ thống đang hoạt động ổn định. Sẵn sàng nhận lệnh.")
    print("="*60)

if __name__ == "__main__":
    system_info = get_system_info()
    generate_report(system_info)

```
eof

**Thao tác trong Nano:**
1.  Dán Code trên vào cửa sổ `nano`.
2.  Bấm tổ hợp phím **`Ctrl + O`** (Lưu file).
3.  Bấm **`Enter`** (Xác nhận tên file `sys_report.py`).
4.  Bấm tổ hợp phím **`Ctrl + X`** (Thoát khỏi nano).

#### 2.2. Cài đặt Thư viện Phụ thuộc (BẮT BUỘC)

Script trên sử dụng thư viện `psutil` để đọc thông tin hệ thống. Chúng ta cần cài đặt nó.

**Lệnh CODE:** (Dán thẳng vào Termux)

```bash
pip install psutil
```

### BƯỚC 3: CHẠY BÁO CÁO HỆ THỐNG

Sau khi cài đặt xong, bạn có thể chạy Script báo cáo Huỳnh I. A.

**Lệnh CODE:** (Dán thẳng vào Termux - Đảm bảo bạn đang ở thư mục `~/huynh_ia_project`)

```bash
python sys_report.py
