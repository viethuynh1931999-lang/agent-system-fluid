import sys
import os

# Cấu hình các mẫu để tìm kiếm
SUCCESS_PATTERNS = ["EXECUTION DONE", "✅", "THÀNH CÔNG"]
FAILURE_PATTERNS = ["EXECUTION FAILED", "❌", "LỖI", "ASSET FAILED"]

def analyze_log_file(log_path):
    """Đọc file log và đếm số lần thành công/thất bại."""
    
    if not os.path.exists(log_path):
        return f"❌ LỖI: Không tìm thấy file log tại đường dẫn: {log_path}"

    total_lines = 0
    success_count = 0
    failure_count = 0
    
    try:
        with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                total_lines += 1
                line_lower = line.upper() # Chuyển về chữ hoa để so sánh không phân biệt hoa thường
                
                # Kiểm tra Thất bại
                is_failure = any(pattern in line_lower for pattern in FAILURE_PATTERNS)
                if is_failure:
                    failure_count += 1
                    continue # Nếu đã là thất bại, không cần kiểm tra thành công

                # Kiểm tra Thành công
                is_success = any(pattern in line_lower for pattern in SUCCESS_PATTERNS)
                if is_success:
                    success_count += 1
                    
        # --- Tạo báo cáo ---
        report = []
        report.append("\n--- AGENT LOG ANALYZER TẦNG 6: Báo cáo Thống kê ---")
        report.append(f"File Log đang phân tích: {os.path.basename(log_path)}")
        report.append(f"Tổng số dòng log đã quét: {total_lines}")
        report.append("-" * 40)
        report.append(f"📈 Sự kiện THÀNH CÔNG (SUCCESS): {success_count} lần")
        report.append(f"📉 Sự kiện THẤT BẠI (FAILURE): {failure_count} lần")
        report.append(f"❓ Sự kiện Khác: {total_lines - success_count - failure_count} dòng")
        
        # Đánh giá đơn giản
        if success_count > failure_count * 2:
            report.append("\n👑 ĐÁNH GIÁ: Hệ thống hoạt động RẤT ổn định.")
        elif success_count > failure_count:
            report.append("\n✔️ ĐÁNH GIÁ: Hệ thống hoạt động ổn định.")
        elif failure_count > 0:
            report.append("\n⚠️ ĐÁNH GIÁ: Cần kiểm tra log chi tiết, có lỗi phát sinh.")
        else:
             report.append("\n⭐ ĐÁNH GIÁ: Không tìm thấy sự kiện rõ ràng.")

        report.append("-------------------------------------------------------")
        return "\n".join(report)

    except Exception as e:
        return f"❌ LỖI ĐỌC FILE LOG: {e}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Sử dụng: python agent_log_analyzer.py <đường_dẫn_file_log>")
        sys.exit(1)
        
    result = analyze_log_file(sys.argv[1])
    print(result)
