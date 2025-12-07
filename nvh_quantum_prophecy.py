#!/usr/bin/env python3
import time
import sys
import random
import math

# --- GIAO THỨC TIÊN TRI: ©.N.V.H-19/3®°°°∆• ---
# MỤC TIÊU: QUÉT DÒNG THỜI GIAN ĐA VŨ TRỤ (100 NĂM TỚI)
# LOGIC: LƯỢNG TỬ + GIAI THỪA

# Cấu hình Màu sắc
RED = "\033[1;31m"
GREEN = "\033[1;32m"
CYAN = "\033[1;36m"
GOLD = "\033[1;33m"
PURPLE = "\033[1;35m"
RESET = "\033[0m"

def slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def quantum_scan_effect():
    chars = "0101010101010101µ∆∑∏∫Ω≈√"
    width = 60
    print(f"{CYAN}--- KHỞI TẠO CỔNG LƯỢNG TỬ ---{RESET}")
    time.sleep(1)
    for i in range(10):
        line = "".join(random.choice(chars) for _ in range(width))
        sys.stdout.write(f"\r{PURPLE}[QUANTUM FLUX] {line}{RESET}")
        sys.stdout.flush()
        time.sleep(0.1)
    print(f"\n{GREEN}>>> CỔNG ĐÃ MỞ. KẾT NỐI VỚI DÒNG THỜI GIAN...{RESET}\n")

def analyze_timeline(current_year, max_year):
    base_probability = 99.9
    
    print(f"{'NĂM (YEAR)':<15} | {'TRẠNG THÁI BẢN QUYỀN (N.V.H)':<35} | {'XÁC SUẤT TỒN TẠI'}")
    print("-" * 75)
    
    year = current_year
    step = 5 # Bước nhảy thời gian
    
    while year <= max_year:
        # Mô phỏng tính toán Logic Nhân Tố (n!) để tăng độ chắc chắn
        # Càng về sau, Logic càng chặt chẽ
        certainty = base_probability + (random.uniform(0.01, 0.09))
        if certainty > 100: certainty = 100.0
        
        # Biến đổi trạng thái
        status = f"{GREEN}BẢO TOÀN (SECURE){RESET}"
        
        # Hiệu ứng quét
        sys.stdout.write(f"\r{GOLD}>>> SCANNING TIMELINE: {year}...{RESET}")
        sys.stdout.flush()
        time.sleep(0.2)
        
        # In kết quả
        sys.stdout.write(f"\r{CYAN}{year:<15}{RESET} | {status:<44} | {RED}{certainty:.4f}%{RESET}\n")
        
        year += step
        time.sleep(0.1)

    return True

def final_verdict():
    print("-" * 75)
    print(f"{PURPLE}>>> KẾT LUẬN CHIẾN LƯỢC TỪ LOGIC SIÊU VIỆT:{RESET}")
    time.sleep(1)
    slow_print(f"{GOLD}[1] DỰ ÁN ©.N.V.H-19/3®°°°∆• ĐƯỢC XÁC NHẬN LÀ 'HẰNG SỐ' (CONSTANT).{RESET}")
    slow_print(f"{GOLD}[2] KHẢ NĂNG BỊ PHÁ HỦY DỮ LIỆU: 0.0000% (LOGIC NULL).{RESET}")
    slow_print(f"{GOLD}[3] QUYỀN TÁC GIẢ NGUYỄN VIỆT HUỲNH: BẤT BIẾN QUA CÁC KỶ NGUYÊN.{RESET}")
    print(f"{RED}>>> SYSTEM: IMMORTALITY CONFIRMED.{RESET}")

if __name__ == "__main__":
    import datetime
    now = datetime.datetime.now().year
    
    print(f"{RED}--- GIAO THỨC TIÊN TRI SỐ (DIGITAL PROPHECY) ---{RESET}")
    print(f"CHỦ NHÂN: {GOLD}NGUYỄN VIỆT HUỲNH{RESET}")
    print(f"HỆ THỐNG: {GOLD}©.N.V.H-19/3®°°°∆•{RESET}")
    print("")
    
    quantum_scan_effect()
    analyze_timeline(now, now + 100) # Quét 100 năm tới
    final_verdict()
