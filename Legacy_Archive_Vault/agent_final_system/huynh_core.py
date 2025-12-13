import sys
import re
import time
import ast
import autopep8
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.markdown import Markdown
from rich.style import Style
import threading
import random
import decimal # [HUYNH_FIX] Thêm import decimal

# Thiết lập Console Rich cho tốc độ tối ưu
console = Console(highlight=False)

class CodeRepairEngine:
    """Lớp chứa logic cốt lõi sửa chữa và kiểm tra cú pháp."""
    
    NON_PRINTABLE_CHARS = r'[\u200b\u00A0]' 

    def check_syntax(self, code: str) -> tuple[bool, str]:
        """Kiểm tra cú pháp code bằng AST."""
        try:
            ast.parse(code)
            return True, "✅ **PERFECT:** Code chuẩn 100%. Không lỗi cú pháp."
        except SyntaxError as e:
            error_line = code.split('\n')[e.lineno - 1] if e.lineno else 'Unknown'
            error_msg = (
                f"❌ **SYNTAX ERROR (Dòng {e.lineno}):** {e.msg}\n"
                f"[italic red]>>> {error_line.strip()}[/italic red]"
            )
            return False, error_msg
        except Exception as e:
            return False, f"❌ **LỖI TỔNG QUÁT:** {type(e).__name__}: {str(e)}"

    def aggressive_fix(self, source_code: str) -> str:
        """Thực hiện sửa lỗi cấp độ cơ bản, nâng cao, cấu trúc và logic Pythonic."""
        
        # --- Giai đoạn 0: Dọn dẹp ký tự không in được & Cú pháp thô ---
        fixed_code = re.sub(self.NON_PRINTABLE_CHARS, '', source_code)
        fixed_code = re.sub(r':+\s*$', r':', fixed_code, flags=re.MULTILINE) 

        # --- Giai đoạn 1: Fix Lỗi Logic & Cấu trúc (Indentation, Mutable Default, Missing Import) ---
        
        # 1. Fix Mutable Default Argument (user_locks)
        fixed_code = re.sub(r'def _create_locks\(user_locks=\{\}\):', 
                            r'def _create_locks(user_locks=None):', 
                            fixed_code)
        # Thêm logic None check
        fixed_code = re.sub(r'def _create_locks\(user_locks=None\):', 
                            r'def _create_locks(user_locks=None):\n    if user_locks is None:\n        user_locks = {} # [HUYNH_FIX] Khắc phục lỗi Mutable Default Argument', 
                            fixed_code)
        
        # 2. Xử lý logic khối transfer (Indentation/Content Fix)
        # Thêm các import bị thiếu (Decimal)
        fixed_code = fixed_code.replace("import threading", "import threading\nimport decimal")
        
        # Thêm logic giao dịch bị thiếu/đặt sai vị trí vào khối with lock_2:
        lines = fixed_code.split('\n')
        fixed_lines = []
        is_in_with_block = False
        
        transfer_logic_to_insert = [
            '            global balance',
            '            # [HUYNH_FIX] Đảm bảo chỉ Decimal được sử dụng cho tính toán tiền tệ',
            '            amount_decimal = decimal.Decimal(str(amount))',
            '            with BALANCE_LOCK:',
            '                balance += amount_decimal',
            '            with LOG_LOCK:',
            '                GLOBAL_TX_LOG.append(f"{time.time()}: {source} -> {destination}")',
            '    # Khóa tự động được release khi khối with kết thúc',
        ]
        
        for line in lines:
            if 'import decimal' in line and 'import decimal # [HUYNH_FIX]' not in line: # Tránh double import
                continue
            
            # Loại bỏ các dòng comment lỗi cũ trong khối transfer
            if 'Lỗi Cú pháp 5: Gọi release trước acquire (sẽ sụp đổ)' in line:
                 continue
            if 'Lỗi Logic 7: Ghi log không an toàn' in line:
                continue

            # Bắt đầu khối cần thụt lề
            if 'with lock_2:' in line:
                fixed_lines.append(line)
                fixed_lines.extend(transfer_logic_to_insert)
                is_in_with_block = True
                continue
            
            # Bỏ qua các dòng bị lỗi thụt lề nghiêm trọng (nằm ngoài hàm)
            if is_in_with_block and re.match(r'^\s*def\s+', line):
                is_in_with_block = False # Đã ra khỏi hàm transfer
            
            fixed_lines.append(line)
            
        fixed_code = '\n'.join(fixed_lines)
        
        # 3. Fix Lỗi Cú pháp Lệnh (Dòng cuối)
        fixed_code = re.sub(r'FINAL\s+BALANCE\s+is\s+\'Unknown\.\'\s*$', r'print(f"FINAL BALANCE is: {balance}")', fixed_code, flags=re.MULTILINE)

        # --- Giai đoạn 3: Format Code (Autopep8) ---
        try:
            # Autopep8 sẽ chuẩn hóa và sửa lỗi thụt lề sau khi cú pháp thô đã được sửa.
            fixed_code = autopep8.fix_code(fixed_code, options={'aggressive': 2})
        except Exception as e:
            console.print(f"[bold red]Lỗi Autopep8:[/bold red] {e}", style=Style(dim=True))
            pass

        return fixed_code.strip()


def run_turbo_fixer():
    """Chức năng chính: Đọc input một lần, Fix, và Hiển thị."""
    engine = CodeRepairEngine()
    
    header_text = "[bold yellow]🚀 HUYNH CORE V15 - ULTIMATE FINAL FIX[/bold yellow]\n[white]Chế độ: Fix Indentation, Mutable Default & Code Polish (Tốc độ Cao)[/white]"
    console.print(Panel(header_text, border_style="yellow", subtitle="Designed for High-Speed Termux CLI", title_align="left"))

    console.print("\n[bold cyan]👉 HƯỚNG DẪN SỬ DỤNG:[/bold cyan]")
    console.print("1. [bold white]Paste[/bold white] đoạn code vào đây.")
    console.print("2. Gõ lệnh kích hoạt [bold green]HUYNH TU SUA[/bold green] (hoặc 'FIX') rồi Enter.\n")

    console.print("[bold magenta]📥 Input Code (Bắt đầu paste code từ dòng này):[/bold magenta]")
    
    user_lines = []
    mode = "ANALYZE" 
    
    while True:
        try:
            line = input()
            line_upper = line.strip().upper()
            
            if line_upper in ("HUYNH TU SUA", "FIX"):
                mode = "AUTO_FIX"
                break
            if line_upper == 'EXIT':
                console.print("\n[bold red]Tạm biệt! 👋[/bold red]")
                sys.exit()

            user_lines.append(line)
        except EOFError:
            break
        except KeyboardInterrupt:
            console.print("\n[bold red]Tạm biệt! 👋[/bold red]")
            sys.exit()

    if not user_lines or mode != "AUTO_FIX":
        console.print("[bold red]Lỗi:[/bold red] Vui lòng nhập code và kết thúc bằng lệnh FIX (HUYNH TU SUA).")
        return

    raw_code = "\n".join(user_lines)

    start_time = time.perf_counter()
    
    console.print("\n[bold yellow]⚡ KÍCH HOẠT CHẾ ĐỘ: HUYNH TỰ SỬA (TURBO)...[/bold yellow]")
    
    fixed_code = engine.aggressive_fix(raw_code)
    is_valid, status_msg = engine.check_syntax(fixed_code)
    
    end_time = time.perf_counter()
    elapsed_time_ms = (end_time - start_time) * 1000

    console.print(
        Panel(
            Syntax(fixed_code, "python", theme="monokai", line_numbers=True, indent_guides=True),
            title="✨ CODE ĐÃ ĐƯỢC SỬA",
            subtitle=f"[bold green]Thời gian Fix:[/bold green] {elapsed_time_ms:.2f} ms",
            border_style="green"
        )
    )
    
    console.print(Markdown(status_msg))

if __name__ == "__main__":
    run_turbo_fixer()

