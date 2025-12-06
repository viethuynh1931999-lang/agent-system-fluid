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
