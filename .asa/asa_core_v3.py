import json
import os
import sys

# DEBUG: Đặt cờ để dễ dàng chuyển chế độ khi cần
DEBUG_MODE = True
LOG_FILE_PATH = os.path.expanduser('~/.asa/status_log.json')

def load_and_process_status():
    """Tải trạng thái từ log hoặc trả về mặc định nếu lỗi/không tồn tại."""
    # Khởi tạo trạng thái mặc định
    status_data = {
        "ASA_Status": "ONLINE",
        "Last_Action": "Reboot_V3_Success",
        "Recent_Error": None,
        "System_Time_VN": "N/A"
    }
    
    # Kiểm tra và Tải log (Chỉ để kiểm tra Indentation)
    try:
        if os.path.exists(LOG_FILE_PATH):
            with open(LOG_FILE_PATH, 'r') as f:
                raw_content = f.read()
                if raw_content.strip():
                    # Thử đọc nội dung JSON (Indentation-sensitive zone)
                    loaded_data = json.loads(raw_content)
                    status_data['Last_Action'] = loaded_data.get('Last_Action', status_data['Last_Action'])
        else:
            # Ghi file status mặc định nếu chưa tồn tại
            with open(LOG_FILE_PATH, 'w') as f:
                json.dump(status_data, f, indent=4)

    except json.JSONDecodeError as e:
        status_data['ASA_Status'] = "CRITICAL_ERROR"
        status_data['Recent_Error'] = f"JSON Syntax Error: {str(e)}"
    except Exception as e:
        status_data['ASA_Status'] = "CRITICAL_ERROR"
        status_data['Recent_Error'] = f"File IO Error: {str(e)}"

    return status_data

if __name__ == "__main__":
    # In ra trạng thái dưới dạng JSON để Shell có thể bắt được
    result = load_and_process_status()
    print(json.dumps(result, indent=2))
