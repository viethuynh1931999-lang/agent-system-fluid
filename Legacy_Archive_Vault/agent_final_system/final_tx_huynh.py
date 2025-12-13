#!/usr/bin/env python3
import threading
import time
import random
import sys
import decimal
import logging
from rich import print as rprint
from rich.console import Console
from rich.panel import Panel

# --- CẤU HÌNH HỆ THỐNG ---
console = Console()

# Cấu hình logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(threadName)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("HUYNH_CORE")

# Cấu hình Precision cho Decimal (Tài chính chính xác tuyệt đối)
decimal.getcontext().prec = 28

# [HUYNH_V50_FIX] Khởi tạo kho tiền: 6 tài khoản, mỗi tk có 100.00
balance = {i: decimal.Decimal('100.00') for i in range(1, 7)}
user_locks = {}

# ----------------------------------------------------------------------
# 1. CORE LOGIC: QUẢN LÝ KHÓA (LOCKS)

def _create_locks(account_ids):
    """Tạo khóa thread-safe cho từng tài khoản."""
    global user_locks
    for i in account_ids:
        if i not in user_locks:
            user_locks[i] = threading.Lock()

# ----------------------------------------------------------------------
# 2. CORE LOGIC: GIAO DỊCH (TRANSACTION ENGINE)

def transfer(source, destination, amount):
    # Tạo ID giao dịch ngẫu nhiên để theo dõi
    tx_id = f"TX-{random.randint(1000,9999)}"
    amount_decimal = decimal.Decimal(str(amount))

    # Kiểm tra đầu vào
    if source == destination or amount_decimal <= 0:
        logger.warning(f"[{tx_id}] ⚠️  Giao dịch HỦY (Lỗi Logic): S:{source} -> D:{destination}")
        return

    # [HUYNH_V46_FIX] DEADLOCK PREVENTION: Luôn khóa ID nhỏ trước
    lock_ids = sorted([source, destination])

    # Kiểm tra xem khóa có tồn tại không
    if lock_ids[0] not in user_locks or lock_ids[1] not in user_locks:
        logger.error(f"[{tx_id}] ❌ LỖI HỆ THỐNG: Không tìm thấy khóa bảo mật cho TK {lock_ids}.")
        return

    lock_1 = user_locks[lock_ids[0]]
    lock_2 = user_locks[lock_ids[1]]

    # --- BẮT ĐẦU VÙNG GIAO DỊCH ATOMIC ---
    with lock_1:
        with lock_2:
            global balance

            # Kiểm tra tài khoản tồn tại
            if source not in balance or destination not in balance:
                logger.error(f"[{tx_id}] 🚫 Lỗi: Tài khoản {source} hoặc {destination} không tồn tại.")
                return

            # [HUYNH_V50_FIX] Kiểm tra số dư
            if balance[source] < amount_decimal:
                logger.warning(f"[{tx_id}] 💸 THẤT BẠI: TK {source} không đủ tiền (Còn: {balance[source]:.2f}).")
                return

            # THỰC HIỆN CHUYỂN TIỀN
            balance[source] -= amount_decimal
            balance[destination] += amount_decimal

            logger.info(f"[{tx_id}] ✅ SUCCESS: {source} -> {destination} | ${amount_decimal:.2f} | (Sư dư mới: S:{balance[source]:.2f}, D:{balance[destination]:.2f})")
    # --- KẾT THÚC VÙNG ATOMIC ---

def run_concurrent_transactions(transactions):
    """Điều phối luồng giao dịch đồng thời"""
    # 1. Thu thập tất cả các tài khoản cần khóa
    involved_accounts = set(balance.keys())
    for s, d, _ in transactions:
        involved_accounts.add(s)
        involved_accounts.add(d)
    
    # 2. Tạo khóa
    _create_locks(list(involved_accounts))

    # 3. Khởi chạy luồng
    threads = []
    rprint(f"[bold cyan]🚀 ĐANG KÍCH HOẠT {len(transactions)} GIAO DỊCH ĐỒNG THỜI...[/bold cyan]")
    
    for i, (src, dst, amt) in enumerate(transactions):
        t_name = f"Worker-{i+1}"
        t = threading.Thread(target=transfer, args=(src, dst, amt), name=t_name)
        threads.append(t)
        t.start()

    # 4. Chờ tất cả hoàn thành
    for t in threads:
        t.join()

    rprint(f"[bold green]🏁 HOÀN TẤT XỬ LÝ ĐA LUỒNG.[/bold green]\n")

# ----------------------------------------------------------------------
# 3. KHU VỰC THỰC THI (MAIN)

if __name__ == "__main__":
    # Dữ liệu mẫu (Gồm cả giao dịch hợp lệ và lỗi)
    sample_transactions = [
        (1, 2, 10.50),  # Hợp lệ
        (3, 4, 20.00),  # Hợp lệ
        (5, 6, 5.00),   # Hợp lệ
        (2, 1, 10.50),  # Trả lại tiền
        (4, 3, 20.00),  # Trả lại tiền
        (6, 5, 5.00),   # Trả lại tiền
        (1, 7, 50.00),  # Lỗi: TK 7 không tồn tại
        (1, 1, 10.00),  # Lỗi: Tự chuyển cho mình
        (5, 6, 1000.0), # Lỗi: Không đủ tiền
        (5, 6, 50.00)   # Hợp lệ
    ]

    initial_sum = sum(balance.values())
    rprint(Panel(f"💰 TỔNG TÀI SẢN BAN ĐẦU: [bold yellow]{initial_sum:.2f}[/bold yellow]", title="ASA KERNEL FINANCE", border_style="cyan"))

    # Chạy giao dịch
    run_concurrent_transactions(sample_transactions)

    # Báo cáo cuối cùng
    rprint("[bold white]════ BẢNG CÂN ĐỐI KẾ TOÁN (FINAL SHEET) ════[/bold white]")
    for acc, money in balance.items():
        rprint(f" • Tài khoản {acc}: [bold green]{money:.2f}[/bold green]")

    final_sum = sum(balance.values())
    
    if final_sum == initial_sum:
        status = "[bold green]✅ BẢO TOÀN TUYỆT ĐỐI (OK)[/bold green]"
    else:
        status = "[bold red]❌ LỖI RÒ RỈ TIỀN TỆ (ERROR)[/bold red]"

    rprint(f"\n➤ Tổng cuối: [bold yellow]{final_sum:.2f}[/bold yellow]")
    rprint(f"➤ Trạng thái Logic: {status}")
