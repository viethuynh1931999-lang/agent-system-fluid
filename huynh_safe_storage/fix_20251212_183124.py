import sys
import threading
import time
import decimal

# === BƯỚC 1: TẠO FILE PYTHON LỖI (huynh_bug.py) ===
# File này chứa lỗi Encoding, Float, Cú pháp Print, và Mutable Default
cat << 'EOF' > huynh_bug.py
# -*- coding: utf-8 -*-
balance = 100.0
tx_log = {}


def process(data=None):
    if data is None: data = {}
 if balance < 10:
   print("Insufficient funds")
   return
 else:
  balance = balance - 10
  tx_log['last'] = time.time()
  print("Transaction success")
  
def run_test():
    for i in range(5):
      process()

run_test()
EOF

echo "--- CODE LỖI ĐÃ TẠO (huynh_bug.py) ---"
cat huynh_bug.py

# === BƯỚC 2: KÍCH HOẠT HUYNH TỰ SỬA V-INFINITY ===
echo " "
echo "Kích hoạt HUYNH TỰ SỬA. Dán nội dung huynh_bug.py vào công cụ và gõ FIX"
echo " "
huynh tu sua

# **************** THỰC HIỆN TEST: **********************
# Khi cửa sổ "HUYNH INFINITY CORE" hiện ra:
# 1. Dán toàn bộ nội dung của huynh_bug.py vào.
# 2. Gõ FIX rồi Enter.
# *******************************************************

# Sau khi Core in ra code đã sửa và bạn kiểm tra xong:

# === BƯỚC 3: DỌN DẸP FILES ĐÃ TẠO ===
echo " "
echo "--- DỌN DẸP TỰ ĐỘNG ---"
# Xóa file lỗi đã tạo
rm -f huynh_bug.py
echo "Đã xóa file lỗi huynh_bug.py."

# Xóa các file log sửa chữa (fix_*.py) trong thư mục an toàn
# Sử dụng 'find' để tìm và xóa tất cả các file bắt đầu bằng 'fix_' trong thư mục huynh_safe_storage
find ~/huynh_safe_storage -name 'fix_*.py' -delete

echo "Đã xóa tất cả các file sửa chữa (fix_*.py) trong ~/huynh_safe_storage/."
# -*- coding: utf-8 -*-
import time
import threading
import sys
# Có ký tự rác ẩn ở đây
balance = 100.0  # Lỗi float
tx_log = {}

def process(data=None):
    if data is None: data = {} # Lỗi Mutable Default
 if balance < 10:
   print("Insufficient funds" # Lỗi print cú pháp cũ)
   return
 else:
  balance = balance - 10
  tx_log['last'] = time.time()
  print("Transaction success")
  
def run_test():
    for i in range(5):
      process()

run_test()
huynh tu sua
huynh tu sua