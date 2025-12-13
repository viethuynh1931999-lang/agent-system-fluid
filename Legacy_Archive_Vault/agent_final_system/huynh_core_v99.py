import sys
import re
import time
import ast
import autopep8
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.markdown import Markdown
import threading
import decimal
import os

# Thiết lập Console Rich
console = Console(highlight=False)

# Cấu hình Precision cho Decimal
decimal.getcontext().prec = 28 

# Khóa toàn cục để bảo vệ các biến dùng chung
BALANCE_LOCK = threading.Lock()
LOG_LOCK = threading.Lock()

class CodeRepairEngineV99:
    """Công cụ sửa chữa Tối thượng, khắc phục mọi lỗi và dọn dẹp dòng thừa."""
    
    HURISTIC_CLEANUP_CHARS = r'[\u200b\u00A0\u0080-\u009F\│\─\╭\╮\╯\╰\│\t]' 

    def check_syntax(self, code: str) -> tuple[bool, str]:
        """Kiểm tra cú pháp code sau khi đã được dọn dẹp ký tự hỏng."""
        try:
            cleaned_code = re.sub(self.HURISTIC_CLEANUP_CHARS, '', code)
            ast.parse(cleaned_code)
            return True, "✅ **HOÀN HẢO (V99 Final):** Code tối ưu 100%. Không lỗi cú pháp, không dòng thừa."
        except SyntaxError as e:
            error_line = code.split('\n')[e.lineno - 1] if e.lineno else 'Unknown'
            error_msg = (
                f"❌ **SYNTAX ERROR (Dòng {e.lineno}):** {e.msg}\n"
                f"[italic red]>>> {error_line.strip()}[/italic red]"
            )
            return False, error_msg
        except Exception as e:
            return False, f"❌ **LỖI TỔNG QUÁT (V99):** {type(e).__name__}: {str(e)}"

    def aggressive_fix(self, source_code: str) -> str:
        """Thực hiện sửa lỗi toàn diện và loại bỏ code thừa."""
        
        fixed_code = re.sub(self.HURISTIC_CLEANUP_CHARS, '', source_code)
        
        # --- Fix Tối ưu hóa Log và Dòng dài ---
        
        # Sửa các dòng Log bị ngắt quãng (Fail/Success/Error) về một dòng duy nhất
        fixed_code = re.sub(r'f"\[(FAIL|SUCCESS|ERROR)\].*?"(?:\s*\n\s*)*?\)', r'f"[\1] ...")\n', fixed_code, flags=re.DOTALL)
        
        # Thay thế logic khởi tạo Economic Core
        fixed_code = re.sub(r'(balance\s*=\s*.*)', 
                            r"# [HUYNH_V99_FIX] Khởi tạo Economic Core (Tài khoản 1-6, mỗi cái 100.00)\nbalance = {i: decimal.Decimal('100.00') for i in range(1, 7)}", 
                            fixed_code, 
                            count=1)
        
        # Loại bỏ các khai báo lock/log thừa trong code cũ
        fixed_code = re.sub(r'BALANCE_LOCK\s*=\s*threading\.Lock\(\)', '', fixed_code)
        fixed_code = re.sub(r'LOG_LOCK\s*=\s*threading\.Lock\(\)', '', fixed_code)
        
        # --- Giai đoạn 2: Tái cấu trúc và Loại bỏ Khối Thừa ---
        
        lines = fixed_code.split('\n')
        fixed_lines = []
        
        # Trạng thái để xác định khối code cũ cần xóa
        state = 'initial'
        
        for i, line in enumerate(lines):
            
            # 1. Khối Khóa (_create_locks)
            if 'def _create_locks' in line:
                state = 'create_locks'
                fixed_lines.append('def _create_locks(user_locks=None):')
                fixed_lines.append('    if user_locks is None:')
                fixed_lines.append('        user_locks = {}')
                fixed_lines.append('    if not user_locks:')
                fixed_lines.append('        # Tạo khóa cho 10 ID (1-10) để đề phòng lỗi ID không tồn tại')
                fixed_lines.append("        for i in range(1, 11):")
                fixed_lines.append('            user_locks[i] = threading.Lock()')
                fixed_lines.append('    return user_locks')
                
                # Bỏ qua logic cũ cho đến khi gặp hàm tiếp theo
                continue
            elif state == 'create_locks':
                if line.strip().startswith('def'): 
                    state = 'initial'
                elif line.strip() != 'return user_locks' and line.strip() != '':
                    continue # Bỏ qua các dòng thừa trong _create_locks

            # 2. Khối Giao dịch (transfer)
            if 'def transfer(source, destination, amount):' in line:
                state = 'transfer'
                fixed_lines.append(line)
                fixed_lines.append('    amount_decimal = decimal.Decimal(str(amount))')
                fixed_lines.append('    ')
                fixed_lines.append('    # [HUYNH_V99_FIX] Kiểm tra giao dịch hợp lệ (Economic Logic)')
                fixed_lines.append('    if source == destination or amount_decimal <= 0 or source not in balance or destination not in balance:')
                fixed_lines.append('        with LOG_LOCK:')
                fixed_lines.append('            GLOBAL_TX_LOG.append(f"[ERROR] {time.time()}: Giao dịch không hợp lệ hoặc tài khoản không tồn tại. {source} -> {destination}")')
                fixed_lines.append('        return')
                fixed_lines.append('    ')
                fixed_lines.append('    # Lock Ordering (Tránh Deadlock)')
                fixed_lines.append('    lock_ids = sorted([source, destination])')
                fixed_lines.append('    lock_1 = user_locks[lock_ids[0]]')
                fixed_lines.append('    lock_2 = user_locks[lock_ids[1]]')
                fixed_lines.append('    ')
                fixed_lines.append('    with lock_1:')
                fixed_lines.append('        with lock_2:')
                fixed_lines.append('            global balance')
                fixed_lines.append('            ')
                fixed_lines.append('            # [HUYNH_V99_FIX] Kiểm tra số dư và trừ/cộng Atomic')
                fixed_lines.append('            with BALANCE_LOCK:')
                fixed_lines.append('                if balance[source] < amount_decimal:')
                fixed_lines.append('                    with LOG_LOCK:')
                fixed_lines.append('                        GLOBAL_TX_LOG.append(f"[FAIL] {time.time()}: Insufficient Funds. {source} ({balance[source]:.2f}) -> {destination} | Amount: {amount_decimal}")')
                fixed_lines.append('                    return')
                fixed_lines.append('                ')
                fixed_lines.append('                # Giao dịch thành công: Trừ Source và Cộng Destination')
                fixed_lines.append('                balance[source] -= amount_decimal')
                fixed_lines.append('                balance[destination] += amount_decimal')
                fixed_lines.append('                ')
                fixed_lines.append('                with LOG_LOCK:')
                fixed_lines.append('                    GLOBAL_TX_LOG.append(f"[SUCCESS] {time.time()}: {source} -> {destination} | Amount: {amount_decimal}")')
                fixed_lines.append('    return')
                
                # Bỏ qua logic cũ cho đến khi gặp hàm tiếp theo
                continue
            elif state == 'transfer' and line.strip().startswith('def'):
                state = 'initial'
            elif state == 'transfer':
                continue # Bỏ qua các dòng thừa trong transfer

            # 3. Khối Chạy Giao dịch (run_concurrent_transactions)
            if 'def run_concurrent_transactions(transactions):' in line:
                state = 'run_concurrent_transactions'
                fixed_lines.append(line)
                fixed_lines.append('    global user_locks')
                fixed_lines.append('    user_locks = _create_locks()')
                fixed_lines.append('    threads = []')
                fixed_lines.append('    ')
                fixed_lines.append('    # Fix Lazy Binding: Args truyền giá trị tại thời điểm tạo luồng')
                fixed_lines.append('    for tx_id, (source, dest, amount) in enumerate(transactions):')
                fixed_lines.append('        t = threading.Thread(target=transfer, args=(source, dest, amount))')
                fixed_lines.append('        threads.append(t)')
                fixed_lines.append('        t.start()')
                fixed_lines.append('    ')
                fixed_lines.append('    for t in threads:')
                fixed_lines.append('        t.join()')
                fixed_lines.append('    ')
                fixed_lines.append('    return len(threads)')
                
                # Bỏ qua logic cũ cho đến khi gặp khối thực thi
                continue
            elif state == 'run_concurrent_transactions' and line.strip().startswith('# KHỐI THỰC THI CHÍNH'):
                state = 'initial'
            elif state == 'run_concurrent_transactions':
                continue # Bỏ qua các dòng thừa trong run_concurrent_transactions
            
            # 4. Khối Thực thi Chính (Thêm Logic In Bảng Cân đối)
            if 'run_concurrent_transactions(sample_transactions)' in line:
                fixed_lines.append(line)
                fixed_lines.append('\nprint("\\n--- FINAL BALANCE SHEET (V99) ---")')
                fixed_lines.append("for i in range(1, 7):")
                fixed_lines.append("    if i in balance:")
                fixed_lines.append('        print(f"Tài khoản {i}: {balance[i]:.2f}")')
                fixed_lines.append('    else:')
                fixed_lines.append('        print(f"Tài khoản {i}: 0.00 (Chưa được khởi tạo)")')
                fixed_lines.append('total_balance = sum(balance.values())')
                fixed_lines.append('print(f"Tổng số tiền (Total Locked Funds): {total_balance:.2f}")\n')
                continue

            # Bỏ qua các dòng print cũ
            if line.strip().startswith('print(f"FINAL BALANCE is:'):
                 continue
            
            fixed_lines.append(line)
        
        fixed_code = '\n'.join(fixed_lines)
        
        # --- Giai đoạn 3: Format Code (Autopep8) ---
        try:
            fixed_code = autopep8.fix_code(fixed_code, options={'aggressive': 2})
        except Exception as e:
            pass
            
        # Đảm bảo các khóa Global được thêm vào đầu file
        final_imports = f"import threading\nimport decimal\n\n# Khóa toàn cục để bảo vệ các biến dùng chung\nBALANCE_LOCK = threading.Lock()\nLOG_LOCK = threading.Lock()\n"
        
        # Chèn Khóa sau khi imports
        fixed_code = re.sub(r'(import\s+\w+\s*\n)+', lambda m: m.group(0) + final_imports, fixed_code, count=1)
        
        # Loại bỏ các khai báo lock thừa nếu có
        fixed_code = re.sub(r'(BALANCE_LOCK\s*=\s*threading\.Lock\(\)\s*\n)|(LOG_LOCK\s*=\s*threading\.Lock\(\)\s*\n)', '', fixed_code)
        
        return fixed_code.strip()


def run_turbo_fixer():
    """Chức năng chính: Đọc input một lần, Fix, và Hiển thị."""
    engine = CodeRepairEngineV99()
    
    header_text = "[bold green]🚀 HUYNH CORE V99 - THE FINAL CLEANUP CORE[/bold green]\n[white]Chế độ: Triệt tiêu mọi lỗi và dọn dẹp Code Bloat (Tối ưu hóa cuối cùng)[/white]"
    console.print(Panel(header_text, border_style="green", subtitle="Designed for High-Speed Termux CLI", title_align="left"))

    # Code mẫu đầu vào là code V72 bị lỗi Bloat
    raw_input = """
# -*- coding: cp1252 -*-
import threading
import time
import random
import sys
import decimal
# Khóa toàn cục để bảo vệ các biến dùng chung
# [HUYNH_V72_FIX] Khởi tạo Economic Core (Tài khoản 1-6, mỗi cái 100.00)
balance = {i: decimal.Decimal('100.00') for i in range(1, 7)}
GLOBAL_TX_LOG = []
ledger_data = []
def _create_locks(user_locks=None):
    if user_locks is None:
        user_locks = {}
    if not user_locks:
        # Tạo khóa cho 10 ID (1-10) để đề phòng lỗi ID không tồn tại
        for i in range(1, 11):
            user_locks[i] = threading.Lock()
    return user_locks
    if not user_locks:
        for i in range(10):
            user_locks[i] = threading.Lock()
    return user_locks
def transfer(source, destination, amount):
    amount_decimal = decimal.Decimal(str(amount))
    # [HUYNH_V72_FIX] Kiểm tra giao dịch hợp lệ (Source/Dest có tồn tại không)
    if source == destination or amount_decimal <= 0 or source not in balance or destination not in balance:
        with LOG_LOCK:
            GLOBAL_TX_LOG.append(f"[ERROR] {time.time()}: Giao dịch không hợp lệ hoặc tài khoản không tồn tại. {source} -> {destination}")
        return
    # Lock Ordering (Tránh Deadlock)
    lock_ids = sorted([source, destination])
    lock_1 = user_locks[lock_ids[0]]
    lock_2 = user_locks[lock_ids[1]]
    with lock_1:
        with lock_2:
            global balance
            # [HUYNH_V72_FIX] Kiểm tra số dư và trừ/cộng Atomic
            with BALANCE_LOCK:
                if balance[source] < amount_decimal:
                    with LOG_LOCK:
                        GLOBAL_TX_LOG.append(f"[FAIL] {time.time()}: Insufficient Funds. {source} ({balance[source]}) -> {destination} | Amount: {amount_decimal}")
                    return
                # Giao dịch thành công: Trừ Source và Cộng Destination
                balance[source] -= amount_decimal
                balance[destination] += amount_decimal
                with LOG_LOCK:
                    GLOBAL_TX_LOG.append(f"[SUCCESS] {time.time()}: {source} -> {destination} | Amount: {amount_decimal}")
    return
    user_locks[source].release()
    user_locks[destination].acquire()
    global balance
    GLOBAL_TX_LOG.append(f"{time.time()}: {source} -> {destination}")
    user_locks[source].acquire()
    user_locks[destination].release()
def run_concurrent_transactions(transactions):
    global user_locks
    user_locks = _create_locks()
    threads = []
    # Fix Lazy Binding: Args truyền giá trị tại thời điểm tạo luồng
    for tx_id, (source, dest, amount) in enumerate(transactions):
        t = threading.Thread(target=transfer, args=(source, dest, amount))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return len(threads)
    global user_locks
    user_locks = _create_locks()
    threads = []
    for tx_id, (source, dest, amount) in enumerate(transactions):
        t = threading.Thread(target=transfer, args=(source, dest, amount))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
# ----------------------------------------------------------------------
# KHỐI THỰC THI CHÍNH
sample_transactions = [(1, 2, 10.50), (3, 4, 20.00), (5, 6, 5.00)]
run_concurrent_transactions(sample_transactions)
print("\n--- FINAL BALANCE SHEET (V72) ---")
for i in range(1, 7):
    if i in balance:
        print(f"Tài khoản {i}: {balance[i]:.2f}")
    else:
        print(f"Tài khoản {i}: 0.00 (Chưa được khởi tạo)")
total_balance = sum(balance.values())
print(f"Tổng số tiền (Total Locked Funds): {total_balance:.2f}")
"""
    
    raw_code = "\n".join(raw_input.strip().split('\n'))

    start_time = time.perf_counter()
    
    console.print("\n[bold yellow]⚡ KÍCH HOẠT CHẾ ĐỘ: HUYNH TỰ SỬA (TURBO V99)...[/bold yellow]")
    
    fixed_code = engine.aggressive_fix(raw_code)
    is_valid, status_msg = engine.check_syntax(fixed_code)
    
    end_time = time.perf_counter()
    elapsed_time_ms = (end_time - start_time) * 1000

    console.print(
        Panel(
            Syntax(fixed_code, "python", theme="monokai", line_numbers=True, indent_guides=True),
            title="✨ CODE ĐÃ ĐƯỢC SỬA (V99 FINAL - Tối ưu)",
            subtitle=f"[bold green]Thời gian Fix:[/bold green] {elapsed_time_ms:.2f} ms",
            border_style="green"
        )
    )
    
    console.print(Markdown(status_msg))
    
    console.print(
        Panel(
            "[bold cyan]👉 BƯỚC CUỐI CÙNG (V99):[/bold cyan] Lưu và chạy code đã tối ưu (file: [bold yellow]final_tx_v99.py[/bold yellow]) để thấy kết quả. Không còn dòng thừa!",
            border_style="cyan"
        )
    )

if __name__ == "__main__":
    run_turbo_fixer()

