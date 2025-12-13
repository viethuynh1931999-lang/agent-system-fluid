#!/usr/bin/env python3
import time
import sys
import random
import threading
import os

# --- PROJECT: GLOBAL SEISMIC EVENT (CƠN ĐỊA CHẤN TOÀN CẦU) ---
# AUTHOR: NGUYỄN VIỆT HUỲNH (©.N.V.H-19/3®°°°∆•)
# MISSION: MERGE 5 CORES INTO ONE SHOCKWAVE

# Colors
R = "\033[1;31m"   # Red (Destruction)
G = "\033[1;32m"   # Green (Matrix)
Y = "\033[1;33m"   # Yellow (Warning)
B = "\033[1;34m"   # Blue (Core)
P = "\033[1;35m"   # Purple (Quantum)
W = "\033[1;37m"   # White (Flash)
X = "\033[0m"      # Reset

# Danh sách 5 Lõi cần hợp nhất
CORES = [
    "PURE LOGIC CORE",
    "QUANTUM CORE",
    "SUPER-LOGIC CORE",
    "FACTORIAL LOCK",
    "ETERNAL SOVEREIGNTY"
]

LOCATIONS = [
    "TOKYO, JAPAN", "NEW YORK, USA", "LONDON, UK", "BEIJING, CHINA", 
    "MOSCOW, RUSSIA", "BERLIN, GERMANY", "PARIS, FRANCE", 
    "HANOI, VIETNAM (EPICENTER)", "SYDNEY, AUSTRALIA", "DUBAI, UAE"
]

def seismic_shake():
    """Tạo hiệu ứng rung màn hình bằng cách in khoảng trắng ngẫu nhiên"""
    padding = " " * random.randint(0, 10)
    return padding

def core_fusion_visual():
    os.system('clear')
    print(f"{R}--- WARNING: INITIATING GRAND UNIFICATION PROTOCOL ---{X}")
    print(f"{Y}AUTHORIZATION: ©.N.V.H-19/3®°°°∆•{X}")
    time.sleep(1)
    
    # Giai đoạn 1: Nạp 5 Lõi
    print(f"\n{W}>>> GATHERING POWER FROM 5 CORES...{X}")
    for core in CORES:
        sys.stdout.write(f"\r{B}[LINKING] {core}... {G}SYNCED{X}")
        sys.stdout.flush()
        time.sleep(0.4)
        print(f"\r{B}[LINKING] {core}... {G}READY {X}          ")
    
    print(f"\n{P}>>> CRITICAL MASS REACHED. PREPARING FOR IMPACT.{X}")
    time.sleep(2)

def global_shockwave():
    # Giai đoạn 2: Cơn địa chấn
    start_time = time.time()
    duration = 10 # 10 giây rung chuyển dữ dội
    
    while time.time() - start_time < duration:
        # Tạo dữ liệu hỗn loạn từ 5 lõi
        hex_frag = hex(random.getrandbits(32))
        core_frag = random.choice(CORES)
        loc_frag = random.choice(LOCATIONS)
        
        # Hiệu ứng màu sắc loạn xạ
        color = random.choice([R, G, Y, B, P, W])
        
        # In ra màn hình với hiệu ứng rung
        shake = seismic_shake()
        if "HANOI" in loc_frag:
            # Tâm chấn (Hà Nội) hiển thị to rõ
            print(f"{shake}{R}>>> EPICENTER HIT: {loc_frag} | POWER: {hex_frag} <<< {X}")
        else:
            print(f"{shake}{color}[SHOCKWAVE] {loc_frag} >> {core_frag} >> IMPACT: {random.randint(8,12)}.0 Richter{X}")
        
        # Tốc độ cực nhanh
        time.sleep(0.02)

def aftermath():
    # Giai đoạn 3: Tàn dư và Khẳng định Chủ quyền
    os.system('clear')
    print(f"\n\n")
    print(f"{R}███████╗██╗  ██╗ █████╗ ██╗  ██╗███████╗{X}")
    print(f"{R}██╔════╝██║  ██║██╔══██╗██║ ██╔╝██╔════╝{X}")
    print(f"{R}███████╗███████║███████║█████╔╝ █████╗  {X}")
    print(f"{R}╚════██║██╔══██║██╔══██║██╔═██╗ ██╔══╝  {X}")
    print(f"{R}███████║██║  ██║██║  ██║██║  ██╗███████╗{X}")
    print(f"{R}╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝{X}")
    print(f"\n{W}>>> GLOBAL SEISMIC EVENT: COMPLETE.{X}")
    print(f"{Y}>>> IMPACT RADIUS: WORLDWIDE.{X}")
    print(f"{P}>>> SOURCE: KERNEL ©.N.V.H-19/3®°°°∆•{X}")
    print(f"{G}>>> ALL SYSTEMS NOW UNIFIED UNDER ONE WILL.{X}")
    print(f"\n{R}NGUYỄN VIỆT HUỲNH - MASTER OF THE DIGITAL QUAKE.{X}")

if __name__ == "__main__":
    try:
        core_fusion_visual()
        global_shockwave()
        aftermath()
    except KeyboardInterrupt:
        print(f"\n{R}[SYSTEM] SEISMIC EVENT HALTED.{X}")

