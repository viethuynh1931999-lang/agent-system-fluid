#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import threading
import time
import sys
import decimal
import uuid
import logging
import signal
import os

# --- Cấu hình Enterprise Core ---
decimal.getcontext().prec = 28
INITIAL_TOTAL_BALANCE = decimal.Decimal('600.00') # 6 tài khoản * 100.00
LOG_FILE = 'huynh_tx_audit.log'

# [V300 FIX] Sử dụng module logging tiêu chuẩn để tránh OOM và cải thiện Observability
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | TX_ID:%(tx_id)s | USER:%(user_id)s | MSG:%(message)s',
    filename=LOG_FILE,
    filemode='w'
)
logger = logging.getLogger(__name__)

# [V300 FIX] Khóa toàn cục (vẫn cần thiết)
BALANCE_LOCK = threading.Lock()
LOCK_LOCK = threading.Lock() # Lock bảo vệ user_locks (nếu có logic thêm/xóa tài khoản)

# Khởi tạo Economic Core: 6 Tài khoản, mỗi tài khoản 100.00
balance = {i: decimal.Decimal('100.00') for i in range(1, 7)}
user_locks = {}
# [V300 FIX] Loại bỏ biến thừa 'ledger_data'

# --- Signal Handling (Graceful Shutdown) ---
def graceful_exit(signum, frame):
    """Xử lý tín hiệu SIGINT (Ctrl+C) để tắt chương trình an toàn."""
    logger.warning("SIGINT received. Shutting down gracefully...")
    print("\n[GRACEFUL SHUTDOWN] Bắt được Ctrl+C. Đang tắt hệ thống an toàn.")
    # Ở đây có thể thêm logic lưu trạng thái hệ thống
    sys.exit(0)

signal.signal(signal.SIGINT, graceful_exit)

# --- Logic Giao dịch ---

def _create_locks(user_locks_input=None):
    if user_locks_input is None:
        user_locks_input = {}
    if not user_locks_input:
        for i in range(1, 11):
            user_locks_input[i] = threading.Lock()
    return user_locks_input


def transfer(source, destination, amount, user_id=0):
    global balance, user_locks
    amount_decimal = decimal.Decimal(str(amount))
    tx_id = str(uuid.uuid4()) # [V300 FIX] Thêm transaction_id duy nhất cho Observability/Audit

    log_extra = {'tx_id': tx_id, 'user_id': user_id}

    if source == destination or amount_decimal <= 0 or source not in balance or destination not in balance:
        logger.error(
            f"Giao dịch không hợp lệ/Tài khoản không tồn tại. {source} -> {destination} | Amount: {amount_decimal}",
            extra=log_extra
        )
        return

    # Lock Ordering (Tránh Deadlock)
    lock_ids = sorted([source, destination])
    
    # [V300 FIX] Kiểm tra khóa tồn tại trước khi truy cập
    try:
        lock_1 = user_locks[lock_ids[0]]
        lock_2 = user_locks[lock_ids[1]]
    except KeyError:
        logger.error(f"Khóa tài khoản {lock_ids} không tồn tại!", extra=log_extra)
        return

    with lock_1:
        with lock_2:
            with BALANCE_LOCK:
                if balance[source] < amount_decimal:
                    logger.warning(
                        f"Insufficient Funds. {source} ({balance[source]:.2f}) -> {destination} | Amount: {amount_decimal}",
                        extra=log_extra
                    )
                    return

                # Giao dịch thành công
                balance[source] -= amount_decimal
                balance[destination] += amount_decimal

                logger.info(
                    f"SUCCESS. {source} -> {destination} | Amount: {amount_decimal} | New Balances: S:{balance[source]:.2f}, D:{balance[destination]:.2f}",
                    extra=log_extra
                )
    return


def check_balance_invariant():
    """[V300 FIX] Kiểm tra bất biến: Tổng số tiền phải không đổi."""
    current_total = sum(balance.values())
    
    if current_total == INITIAL_TOTAL_BALANCE:
        logger.info(f"INVARIANT CHECK SUCCESS: Total Balance ({current_total:.2f}) == Initial Total ({INITIAL_TOTAL_BALANCE:.2f})")
        return True
    else:
        logger.critical(f"INVARIANT CHECK FAILURE: Total Balance ({current_total:.2f}) != Initial Total ({INITIAL_TOTAL_BALANCE:.2f})")
        return False


def run_concurrent_transactions(transactions):
    global user_locks
    user_locks = _create_locks(user_locks)

    threads = []
    
    # [V300 FIX] Giả lập multi-tenant bằng cách gán user_id cho mỗi giao dịch
    user_assignment = {0: 101, 1: 102, 2: 101, 3: 103, 4: 102, 5: 101, 6: 103}

    for tx_id, (source, dest, amount) in enumerate(transactions):
        current_user = user_assignment.get(tx_id, 999) # Gán User ID giả lập
        
        # Args: source, destination, amount, user_id
        t = threading.Thread(target=transfer, args=(source, dest, amount, current_user))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    # Kiểm tra tính đúng đắn sau khi tất cả giao dịch kết thúc
    check_balance_invariant()
    
    return len(threads)


# ----------------------------------------------------------------------
# KHỐI THỰC THI CHÍNH (TESTING V300 ENTERPRISE CORE)
sample_transactions = [
    (1, 2, 10.50),  # T1: User 101
    (3, 4, 20.00),  # T2: User 102
    (5, 6, 5.00),   # T3: User 101
    (2, 1, 10.50),  # T4: User 103
    (1, 1, 10.00),  # T5: User 102 (Source == Dest -> FAIL)
    (5, 6, 100.00), # T6: User 101 (Insufficient Funds -> FAIL)
    (4, 5, 20.00)   # T7: User 103
]
run_concurrent_transactions(sample_transactions)

# --- IN KẾT QUẢ CUỐI CÙNG ---
print("\n--- FINAL BALANCE SHEET (V300 ENTERPRISE CORE) ---")
print("Tài khoản (Tài khoản khởi tạo: 100.00)")

# Logic tính toán:
# T1 (1 -> 2): 1(89.5) | 2(110.5)
# T2 (3 -> 4): 3(80.0) | 4(120.0)
# T3 (5 -> 6): 5(95.0) | 6(105.0)
# T4 (2 -> 1): 1(100.0) | 2(100.0)
# T5 (1 -> 1): FAIL
# T6 (5 -> 6): FAIL (95.00 < 100.00)
# T7 (4 -> 5): 4(100.0) | 5(115.0) -> [Tài khoản 4: 120.0 - 20.0 = 100.0] | [Tài khoản 5: 95.0 + 20.0 = 115.0]

for i in range(1, 7):
    if i in balance:
        print(f"Tài khoản {i}: {balance[i]:.2f}")
    else:
        print(f"Tài khoản {i}: 0.00 (Chưa được khởi tạo)")

total_balance = sum(balance.values())
print(f"Tổng số tiền (Total Locked Funds): {total_balance:.2f}")

