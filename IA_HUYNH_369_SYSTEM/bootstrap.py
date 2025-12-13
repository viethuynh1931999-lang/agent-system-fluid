import subprocess
import sys
import os

REQUIRED_PACKAGES = ['rich', 'thefuzz', 'python-Levenshtein']

def install_packages():
    """Kiểm tra và cài đặt các thư viện bị thiếu"""
    print("--- Verifying Python Dependencies ---")
    try:
        # Sử dụng pip của Python đang chạy để cài đặt
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', *REQUIRED_PACKAGES])
        print("[OK] Dependencies are up to date.")
    except subprocess.CalledProcessError as e:
        print(f"[CRITICAL ERROR] Failed to install packages: {e}")
        print("Please check your internet connection and storage space.")
        sys.exit(1)
    except FileNotFoundError:
        print("[CRITICAL ERROR] 'pip' command not found. Please ensure Python is installed correctly.")
        sys.exit(1)

# Chạy trình cài đặt
install_packages()

print("---------------------------------------")
print("--- Launching IA.HUYNH 3.6.9 Core ---")

# Sau khi cài xong, gọi file não bộ chính
try:
    # Sử dụng os.execv để thay thế tiến trình hiện tại bằng não bộ chính
    # Điều này đảm bảo nó chạy trong cùng môi trường
    os.execv(sys.executable, [sys.executable, 'ia_huynh_369_main.py'])
except FileNotFoundError:
    print("FATAL ERROR: ia_huynh_369_main.py not found!")
    sys.exit(1)

