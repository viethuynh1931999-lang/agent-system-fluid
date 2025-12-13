import threading
import time
import random
import sys
import decimal

# Cấu hình Precision cho Decimal
decimal.getcontext().prec = 28 # Thiết lập độ chính xác cao

# Khóa toàn cục để bảo vệ các biến dùng chung
BALANCE_LOCK = threading.Lock()
LOG_LOCK = threading.Lock()

# [HUYNH_V50_FIX] Sử dụng Dictionary để lưu số dư từng tài khoản (Economic Core)
# Khởi tạo 6 tài khoản (ID 1 đến 6), mỗi tài khoản có 100.00 đơn vị
balance = {i: decimal.Decimal('100.00') for i in range(1, 7)}
GLOBAL_TX_LOG = []
ledger_data = []


def _create_locks(user_locks=None):
    # Khắc phục lỗi Mutable Default Argument
    if user_locks is None:
        user_locks = {}
    if not user_locks:
        # Tạo khóa cho 10 ID (bao gồm cả các ID không dùng)
        for i in range(1, 11): 
            user_locks[i] = threading.Lock()
    return user_locks


def transfer(source, destination, amount):
    amount_decimal = decimal.Decimal(str(amount))
    
    # [HUYNH_V50_FIX] Kiểm tra giao dịch hợp lệ
    if source == destination or amount_decimal <= 0:
        with LOG_LOCK:
            GLOBAL_TX_LOG.append(
                f"[ERROR] {time.time()}: Giao dịch không hợp lệ (Source=Dest hoặc Amount<=0) {source} -> {destination}")
        return

    # Chiến lược tránh Deadlock: Luôn khóa theo thứ tự ID
    # Khóa chỉ cần bảo vệ các tài khoản liên quan
    lock_ids = sorted([source, destination])
    lock_1 = user_locks[lock_ids[0]]
    lock_2 = user_locks[lock_ids[1]]

    # Khóa hai tài khoản theo thứ tự (Lock Ordering)
    with lock_1:
        with lock_2:
            global balance
            
            # [HUYNH_V50_FIX] Kiểm tra số dư (Atomic Check/Debit)
            with BALANCE_LOCK:
                if balance[source] < amount_decimal:
                    # Ghi log thất bại
                    with LOG_LOCK:
                        GLOBAL_TX_LOG.append(
                            f"[FAIL] {time.time()}: Insufficient Funds. {source} ({balance[source]}) -> {destination} | Amount: {amount_decimal}")
                    return

                # THÀNH CÔNG: Trừ tiền từ Source và Cộng tiền vào Destination
                balance[source] -= amount_decimal
                balance[destination] += amount_decimal
                
                # Ghi Log thành công
                with LOG_LOCK:
                    GLOBAL_TX_LOG.append(
                        f"[SUCCESS] {time.time()}: {source} -> {destination} | Amount: {amount_decimal} | New Balances: S:{balance[source]}, D:{balance[destination]}")
    return 


def run_concurrent_transactions(transactions):
    global user_locks
    # [HUYNH_V50_FIX] Đảm bảo khóa được tạo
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
# Giao dịch mẫu: (Source, Destination, Amount)
sample_transactions = [
    (1, 2, 10.50),  # 1 (100 -> 89.5), 2 (100 -> 110.5)
    (3, 4, 20.00),  # 3 (100 -> 80.0), 4 (100 -> 120.0)
    (5, 6, 5.00),   # 5 (100 -> 95.0), 6 (100 -> 105.0)
    (2, 1, 10.50),  # Giao dịch ngược lại
    (4, 3, 20.00),
    (6, 5, 5.00),
    (1, 7, 50.00),  # Tài khoản 7 không tồn tại, nhưng khóa 7 có (ID 1-10)
    (1, 1, 10.00),  # Giao dịch không hợp lệ (Source == Dest)
    (5, 6, 100.00)  # Thử giao dịch thất bại (5 chỉ còn 95.0, không đủ 100)
]
run_concurrent_transactions(sample_transactions)

# In số dư cuối cùng của các tài khoản chính
print("\n--- FINAL BALANCE SHEET ---")
for i in range(1, 7):
    print(f"Tài khoản {i}: {balance[i]:.2f}")

# Kiểm tra tổng số tiền (nên bằng 600.00)
total_balance = sum(balance.values())
print(f"Tổng số tiền đã Khóa (Total Locked Funds): {total_balance:.2f}")

