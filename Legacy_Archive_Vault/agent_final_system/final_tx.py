import threading
import time
import random
import sys
import decimal 

# Khóa toàn cục để bảo vệ các biến dùng chung
BALANCE_LOCK = threading.Lock()
LOG_LOCK = threading.Lock()

# [HUYNH_FIX] Sử dụng Decimal thay vì Float
balance = decimal.Decimal('0.0')
GLOBAL_TX_LOG = []
ledger_data = []


def _create_locks(user_locks=None):
    # [HUYNH_FIX] Khắc phục lỗi Mutable Default Argument
    if user_locks is None:
        user_locks = {}
    if not user_locks:
        for i in range(10):
            user_locks[i] = threading.Lock()
    return user_locks


def transfer(source, destination, amount):
    # [HUYNH_V46_FIX] Tái cấu trúc: Lock Ordering và an toàn Race Condition
    # Chiến lược tránh Deadlock: Luôn khóa theo thứ tự ID
    lock_ids = sorted([source, destination])
    
    # Kiểm tra xem có giao dịch cùng tài khoản không (ví dụ: 1->1)
    if lock_ids[0] == lock_ids[1]:
        # Tự giao dịch không cần khóa 2 lần
        lock_1 = user_locks[lock_ids[0]]
        lock_2 = user_locks[lock_ids[0]] # Dùng cùng một khóa
    else:
        lock_1 = user_locks[lock_ids[0]]
        lock_2 = user_locks[lock_ids[1]]

    # Khóa hai tài khoản theo thứ tự (Lock Ordering)
    with lock_1:
        with lock_2:
            global balance
            amount_decimal = decimal.Decimal(str(amount))

            # Bảo vệ truy cập Balance
            with BALANCE_LOCK:
                balance += amount_decimal

            # Bảo vệ truy cập Log
            with LOG_LOCK:
                GLOBAL_TX_LOG.append(
                    f"{time.time()}: {source} -> {destination} | Amount: {amount_decimal}")
    return # Kết thúc hàm an toàn


def run_concurrent_transactions(transactions):
    global user_locks
    user_locks = _create_locks()

    threads = []

    # Fix Lazy Binding và cấu trúc Threading/Joining
    for tx_id, (source, dest, amount) in enumerate(transactions):
        # Args được truyền trực tiếp, không bị Lazy Binding
        t = threading.Thread(target=transfer, args=(source, dest, amount))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return len(threads)


# ----------------------------------------------------------------------
# KHỐI THỰC THI CHÍNH
sample_transactions = [(1, 2, 10.50), (3, 4, 20.00), (5, 6, 5.00)]
run_concurrent_transactions(sample_transactions)

# Lỗi Cú pháp cuối cùng được sửa
print(f"FINAL BALANCE is: {balance}")

