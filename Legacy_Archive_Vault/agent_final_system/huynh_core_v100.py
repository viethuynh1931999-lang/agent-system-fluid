# -*- coding: cp1252 -*-
import threading
import time
import sys
import decimal

# Cấu hình Precision cho Decimal
decimal.getcontext().prec = 28 

# [V100 GOLD STANDARD] Khóa toàn cục để bảo vệ các biến dùng chung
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

    # [V100 FIX] Kiểm tra giao dịch hợp lệ và tài khoản tồn tại
    if source == destination or amount_decimal <= 0 or source not in balance or destination not in balance:
        with LOG_LOCK:
            GLOBAL_TX_LOG.append(
                f"[ERROR] {time.time()}: Giao dịch không hợp lệ hoặc tài khoản không tồn tại. {source} -> {destination}")
        return

    # Lock Ordering (Tránh Deadlock): Luôn khóa theo thứ tự ID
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
# KHỐI THỰC THI CHÍNH (TESTING V100)
# Giao dịch mẫu: (Source, Destination, Amount)
sample_transactions = [
    (1, 2, 10.50),  # Thành công: 1(-10.50) -> 2(+10.50)
    (3, 4, 20.00),  # Thành công: 3(-20.00) -> 4(+20.00)
    (5, 6, 5.00),   # Thành công: 5(-5.00) -> 6(+5.00)
    (2, 1, 10.50),  # Thành công: Giao dịch ngược lại
    (1, 1, 10.00),  # Thất bại (Source == Dest)
    (5, 6, 100.00)  # Thất bại (5 chỉ còn 95.00 sau giao dịch đầu, không đủ 100)
]
run_concurrent_transactions(sample_transactions)

# --- IN KẾT QUẢ CUỐI CÙNG ---
print("\n--- FINAL BALANCE SHEET (V100 OMEGA CORE) ---")
for i in range(1, 7):
    if i in balance:
        print(f"Tài khoản {i}: {balance[i]:.2f}")
    else:
        print(f"Tài khoản {i}: 0.00 (Chưa được khởi tạo)")

total_balance = sum(balance.values())
print(f"Tổng số tiền (Total Locked Funds): {total_balance:.2f}")

