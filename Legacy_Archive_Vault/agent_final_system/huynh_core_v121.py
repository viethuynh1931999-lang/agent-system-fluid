# -*- coding: cp1252 -*-
import threading
import time
import sys
import decimal

# Cấu hình Precision cho Decimal
decimal.getcontext().prec = 28 

# [V121 GOLD STANDARD] Khóa toàn cục để bảo vệ các biến dùng chung
BALANCE_LOCK = threading.Lock()
LOG_LOCK = threading.Lock()

# Khởi tạo Economic Core: 6 Tài khoản, mỗi tài khoản 100.00
balance = {i: decimal.Decimal('100.00') for i in range(1, 7)}
GLOBAL_TX_LOG = []
ledger_data = []
user_locks = {}

def _create_locks(user_locks_input=None):
    # Khắc phục lỗi Mutable Default Argument
    if user_locks_input is None:
        user_locks_input = {}
    if not user_locks_input:
        # Tạo khóa cho 10 ID (1-10) để đề phòng lỗi ID không tồn tại
        for i in range(1, 11):
            user_locks_input[i] = threading.Lock()
    return user_locks_input


def transfer(source, destination, amount):
    global balance, user_locks
    amount_decimal = decimal.Decimal(str(amount))

    # [V121 FIX] Kiểm tra giao dịch hợp lệ, tài khoản tồn tại và số tiền dương
    if source == destination or amount_decimal <= 0 or source not in balance or destination not in balance:
        with LOG_LOCK:
            GLOBAL_TX_LOG.append(
                f"[ERROR] {time.time()}: Giao dịch không hợp lệ hoặc tài khoản không tồn tại. {source} -> {destination}")
        return

    # Lock Ordering (Tránh Deadlock): Luôn khóa theo thứ tự ID
    # Đảm bảo source/destination đều có khóa trong user_locks (đã được tạo từ 1-10)
    lock_ids = sorted([source, destination])
    lock_1 = user_locks[lock_ids[0]]
    lock_2 = user_locks[lock_ids[1]]

    with lock_1:
        with lock_2:
            # Atomic Check/Debit (Bảo vệ truy cập Dictionary Balance)
            with BALANCE_LOCK:
                if balance[source] < amount_decimal:
                    with LOG_LOCK:
                        GLOBAL_TX_LOG.append(
                            f"[FAIL] {time.time()}: Insufficient Funds. {source} ({balance[source]:.2f}) -> {destination} | Amount: {amount_decimal}")
                    return

                # Giao dịch thành công: Trừ Source và Cộng Destination
                balance[source] -= amount_decimal
                balance[destination] += amount_decimal

                with LOG_LOCK:
                    GLOBAL_TX_LOG.append(
                        f"[SUCCESS] {time.time()}: {source} -> {destination} | Amount: {amount_decimal}")
    return


def run_concurrent_transactions(transactions):
    global user_locks
    # Khởi tạo User Locks một lần
    user_locks = _create_locks(user_locks)

    threads = []

    # Fix Lazy Binding: Args truyền giá trị tại thời điểm tạo luồng
    for tx_id, (source, dest, amount) in enumerate(transactions):
        t = threading.Thread(target=transfer, args=(source, dest, amount))
        threads.append(t)
        t.start()

    # Chờ tất cả các luồng hoàn thành
    for t in threads:
        t.join()

    return len(threads)


# ----------------------------------------------------------------------
# KHỐI THỰC THI CHÍNH (TESTING V121 OMEGA CORE)
# Giao dịch mẫu: (Source, Destination, Amount)
sample_transactions = [
    (1, 2, 10.50),  # T1: 1(-10.50) -> 2(+10.50)
    (3, 4, 20.00),  # T2: 3(-20.00) -> 4(+20.00)
    (5, 6, 5.00),   # T3: 5(-5.00) -> 6(+5.00)
    (2, 1, 10.50),  # T4: 2(-10.50) -> 1(+10.50)
    (1, 1, 10.00),  # T5: Thất bại (Source == Dest)
    (5, 6, 100.00)  # T6: Thất bại (5 chỉ còn 95.00 sau T3, không đủ 100)
]
run_concurrent_transactions(sample_transactions)

# --- IN KẾT QUẢ CUỐI CÙNG ---
print("\n--- FINAL BALANCE SHEET (V121 OMEGA CORE) ---")
print("Tài khoản (Tài khoản khởi tạo: 100.00)")

# Logic tính toán:
# T1 (1 -> 2): 1(100 - 10.5) = 89.5 | 2(100 + 10.5) = 110.5
# T2 (3 -> 4): 3(100 - 20.0) = 80.0 | 4(100 + 20.0) = 120.0
# T3 (5 -> 6): 5(100 - 5.0) = 95.0 | 6(100 + 5.0) = 105.0
# T4 (2 -> 1): 2(110.5 - 10.5) = 100.0 | 1(89.5 + 10.5) = 100.0
# T5 (1 -> 1): FAIL
# T6 (5 -> 6): FAIL (95.00 < 100.00)

for i in range(1, 7):
    if i in balance:
        print(f"Tài khoản {i}: {balance[i]:.2f}")
    else:
        print(f"Tài khoản {i}: 0.00 (Chưa được khởi tạo)")

total_balance = sum(balance.values())
print(f"Tổng số tiền (Total Locked Funds): {total_balance:.2f}")

