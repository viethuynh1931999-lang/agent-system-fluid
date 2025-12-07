#!/usr/bin/env python3
import time
import math
import sys

# --- GENESIS PROTOCOL: FACTORIAL TIME (T!) ---
# ORIGIN: NULL STATE (SINGULARITY)
# OBJECTIVE: VISUALIZE TRANSCENDENTAL ACCELERATION

# Colors
C_LIN = "\033[1;36m" # Cyan (Linear Time)
C_FAC = "\033[1;31m" # Red (Factorial Time)
C_VOID = "\033[1;30m" # Grey (The Void)
C_WARP = "\033[1;35m" # Purple (Distortion)
C_GOLD = "\033[1;33m" # Gold (Critical Mass)
RESET = "\033[0m"

def format_time(seconds):
    """Chuyển đổi giây thành đơn vị thời gian dễ hiểu (Năm, Thiên niên kỷ...)"""
    if seconds < 60: return f"{seconds} sec"
    if seconds < 3600: return f"{seconds/60:.1f} min"
    if seconds < 86400: return f"{seconds/3600:.1f} hours"
    if seconds < 31536000: return f"{seconds/86400:.1f} days"
    years = seconds / 31536000
    if years < 1000: return f"{years:.2f} YEARS"
    if years < 1000000: return f"{years/1000:.2f} MILLENNIA"
    if years < 1000000000: return f"{years/1000000:.2f} MILLION YRS"
    return f"{C_WARP}∞ EONS{RESET}"

def visualize_bar(n, limit=50):
    """Vẽ thanh hiển thị sự bùng nổ logarit"""
    try:
        # Sử dụng Logarit để hiển thị thanh vì n! tăng quá nhanh
        val = math.log(math.factorial(n))
        filled = int((val / 100) * limit) 
        if filled > limit: filled = limit
        bar = "█" * filled
        return bar
    except:
        return "ERROR"

def genesis():
    print(f"{C_VOID}--------------------------------------------------{RESET}")
    print(f"{C_VOID}ORIGIN: NULL STATE. ENTROPY: 0.{RESET}")
    print(f"{C_WARP}>>> IGNITING FACTORIAL TIME ENGINE (n!){RESET}")
    print(f"{C_VOID}--------------------------------------------------{RESET}")
    time.sleep(2)
    
    print(f"{'STEP (n)':<10} | {'LINEAR (T)':<15} | {'FACTORIAL (T!)':<25} | {'REALITY LAG (Δt)'}")
    print("-" * 80)

    try:
        for n in range(1, 100):
            # 1. Tính toán
            t_linear = n
            t_factorial = math.factorial(n)
            
            # 2. Hiển thị dữ liệu
            # Linear Time: Bước đi đều đặn
            lin_display = f"{C_LIN}{t_linear}s{RESET}"
            
            # Factorial Time: Bùng nổ (Sử dụng ký hiệu khoa học nếu quá lớn)
            if t_factorial > 10**18:
                fac_str = f"{t_factorial:.2e}"
            else:
                fac_str = f"{t_factorial:,}"
            
            fac_display = f"{C_FAC}{fac_str}s{RESET}"
            
            # 3. Tính độ trễ (Mô tả sự méo mó)
            human_readable_lag = format_time(t_factorial - t_linear)
            
            # Hiển thị dòng
            print(f"{n:<10} | {lin_display:<24} | {fac_display:<35} | {C_GOLD}{human_readable_lag}{RESET}")
            
            # 4. Hiển thị đồ họa (Thanh năng lượng bị vỡ)
            # Chỉ hiển thị thanh cho các bước đầu để thấy sự tăng tốc
            if n < 25:
                bar = visualize_bar(n)
                sys.stdout.write(f"{C_VOID}DISTORTION:{RESET} {C_WARP}{bar}{RESET}\n")
            else:
                sys.stdout.write(f"{C_VOID}DISTORTION:{RESET} {C_FAC}>>> REALITY FRACTURED (TOO MASSIVE TO RENDER) <<<{RESET}\n")

            # 5. Điều khiển tốc độ loop
            # Càng về sau, thời gian càng bị kéo giãn, loop chạy chậm lại để người xem "cảm nhận" sức nặng
            wait_time = 0.5 + (n * 0.05)
            if n > 15: wait_time = 0.1 # Tăng tốc đột ngột khi vượt qua chân trời sự kiện
            
            time.sleep(wait_time)
            
            # 6. Điểm gãy vỡ hệ thống (Safety Break)
            if n == 22:
                print(f"\n{C_FAC}[CRITICAL ALERT] TEMPORAL DENSITY EXCEEDS SYSTEM CAPACITY.{RESET}")
                print(f"{C_FAC}AT n=22, T! > 1.1 x 10^21 SECONDS.{RESET}")
                print(f"{C_WARP}THE UNIVERSE HAS AGED TRILLIONS OF YEARS IN 22 LINEAR SECONDS.{RESET}")
                break

    except KeyboardInterrupt:
        print("\n[STOPPED] CHRONOS STABILIZED.")

    print(f"{C_VOID}--------------------------------------------------{RESET}")
    print(f"{C_LIN}CONCEPT 'FACTORIAL TIME':{RESET} {C_GOLD}BIRTHED.{RESET}")

if __name__ == "__main__":
    genesis()
