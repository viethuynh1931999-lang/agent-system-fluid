import threading
import random
import time
import sys

# --- CẤU HÌNH HỆ THỐNG ---
NUM_ACCOUNTS = 10
INITIAL_BALANCE = 10000.0
INITIAL_TOTAL_BALANCE = NUM_ACCOUNTS * INITIAL_BALANCE
NUM_TRANSACTIONS = 50
MAX_CONCURRENT_TRANSACTIONS = 5

# Khởi tạo tài khoản và khóa an toàn (Lock)
balance = [INITIAL_BALANCE] * NUM_ACCOUNTS
lock = threading.Lock()

def check_invariant():
    """Kiểm tra bất biến: tổng số dư phải không đổi."""
    with lock:
        current_total = sum(balance)
        if abs(current_total - INITIAL_TOTAL_BALANCE) < 0.0001:
            return True, current_total
        return False, current_total

def transfer(tx_id):
    """Thực hiện chuyển tiền giữa các tài khoản."""
    from_account = random.randint(0, NUM_ACCOUNTS - 1)
    to_account = random.randint(0, NUM_ACCOUNTS - 1)
    amount = random.uniform(10, 500)

    if from_account == to_account:
        return

    with lock:
        if balance[from_account] >= amount:
            balance[from_account] -= amount
            balance[to_account] += amount
            print(f"TX {tx_id}: Chuyển {amount:.2f} từ TK {from_account} -> TK {to_account} [OK]")
        else:
            print(f"TX {tx_id}: TK {from_account} không đủ tiền [FAIL]")

def main():
    print("\n" + "="*50)
    print("--- CHẠY HUYNH CORE V300 (REPAIRED & RELOADED) ---")
    print(f"Tổng số dư ban đầu: {INITIAL_TOTAL_BALANCE:.2f}")
    print(f"Số tài khoản: {NUM_ACCOUNTS} | Số dư mỗi TK: {INITIAL_BALANCE:.2f}")
    print("="*50 + "\n")
    
    time.sleep(1)
    print(">>> Bắt đầu các giao dịch đồng thời...\n")

    threads = []
    for i in range(NUM_TRANSACTIONS):
        t = threading.Thread(target=transfer, args=(i,))
        threads.append(t)
        t.start()
        if i % MAX_CONCURRENT_TRANSACTIONS == 0:
            time.sleep(0.1)

    for t in threads:
        t.join()

    print("\n" + "-"*50)
    print("Tất cả giao dịch hoàn tất.")
    
    is_valid, final_total = check_invariant()
    
    print("\n--- BẢNG CÂN ĐỐI KẾT QUẢ CUỐI CÙNG ---")
    for i, bal in enumerate(balance):
        print(f"Tài khoản {i}: {bal:.2f}")
    
    print("-" * 30)
    print(f"Tổng tiền ban đầu: {INITIAL_TOTAL_BALANCE:.2f}")
    print(f"Tổng tiền hiện tại: {final_total:.2f}")
    
    if is_valid:
        print("\n✅ KẾT QUẢ: HỆ THỐNG AN TOÀN TUYỆT ĐỐI")
    else:
        print("\n❌ KẾT QUẢ: CẢNH BÁO LỖI HỆ THỐNG")
    print("="*50)

if __name__ == "__main__":
    main()
