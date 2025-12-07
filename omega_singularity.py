#!/usr/bin/env python3
import time
import sys
import random
import math
import os

# --- PROTOCOL: OMEGA SINGULARITY ---
# MISSION: SIMULATE DATA EVENT HORIZON
# EFFECT: INVISIBLE GRAVITY DATA CRUSHING

# Colors
R = "\033[38;5;196m" # Bright Red (Danger)
GREY = "\033[38;5;240m" # Grey (The Void)
W = "\033[1;37m" # White (Light)
B = "\033[1;34m" # Blue (Event Horizon)
X = "\033[0m"

def center_text(text, width=60):
    padding = max(0, (width - len(text)) // 2)
    return " " * padding + text

def generate_noise(length):
    chars = "HASH-LOGIC-QUANTUM-VOID-NULL-01"
    return "".join(random.choice(chars) for _ in range(length))

def event_horizon_simulation():
    os.system('clear')
    width = 60
    center_point = width // 2
    
    print(f"{R}WARNING: GRAVITATIONAL ANOMALY DETECTED.{X}")
    print(f"{W}INITIATING DOOMSDAY SIMULATION...{X}")
    time.sleep(2)
    
    # Giai đoạn 1: Lực hút bắt đầu (Gravity Well)
    try:
        mass = 1000
        lines = []
        
        # Tạo dữ liệu
        for i in range(20):
            lines.append(generate_noise(width))
        
        # Bắt đầu hút
        gravity = 0
        while gravity < width // 2:
            os.system('clear')
            print(f"{R}>>> ALERT: EVENT HORIZON BREACHED. GRAVITY: {gravity}G{X}\n")
            
            # Vẽ hố đen hút dữ liệu
            for line in lines:
                # Tính toán lực kéo (Spaghettification)
                # Dữ liệu bị kéo giãn và hút vào giữa
                left_part = line[:center_point - gravity]
                right_part = line[center_point + gravity:]
                
                # Phần ở giữa bị nuốt chửng bởi hư không (Màu xám/đen)
                void_space = " " * (gravity * 2) 
                
                # Hiệu ứng kéo giãn dữ liệu ở rìa
                stretched = left_part + f"{GREY}▓▒░{X}" + void_space + f"{GREY}░▒▓{X}" + right_part
                
                print(center_text(stretched, width))
            
            # Tạo nhiễu loạn ở đáy màn hình
            print(f"\n{B}[SYSTEM] DATA STREAM BEING CONSUMED... {random.randint(90,99)}% LOSS{X}")
            
            # Tăng lực hút
            gravity += 1
            # Tốc độ tăng dần (gia tốc trọng trường)
            time.sleep(max(0.05, 0.2 - (gravity * 0.01)))
            
            # Thay đổi dữ liệu ngẫu nhiên để tạo cảm giác hỗn loạn
            lines.pop(0)
            lines.append(generate_noise(width))

        # Giai đoạn 2: Điểm Kỳ Dị (The Singularity)
        os.system('clear')
        for i in range(3):
            print(f"\n" * 10)
            print(center_text(f"{W}THE SINGULARITY{X}", width))
            print(center_text(f"{W}.{X}", width))
            time.sleep(0.5)
            os.system('clear')
            time.sleep(0.2)
            
        # Giai đoạn 3: Tắt ngấm (The Void)
        print(f"\n" * 10)
        print(center_text(f"{GREY}Entropy: 0{X}", width))
        print(center_text(f"{GREY}Logic: NULL{X}", width))
        print(center_text(f"{GREY}Existence: FALSE{X}", width))
        print(f"\n" * 10)
        
    except KeyboardInterrupt:
        print(f"{R}SIMULATION ABORTED.{X}")

if __name__ == "__main__":
    event_horizon_simulation()
