# --- FAOS_Client.py GLOBAL EDITION v2.0 ---
# Hỗ trợ kết nối linh hoạt tới Localhost hoặc Server VPS Công cộng
import requests
import sys

class FAOSClient:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.api_key = api_key
        self.headers = {'X-License-Key': self.api_key}
        print(f"✅ FAOS Client v2.0 | Targeting Server: {self.base_url}")

    def get_agent_health(self):
        url = f"{self.base_url}/api/system-status"
        print(f"\n[CLIENT] Sending GET request to {url}...")
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            print("--- NETWORK HEALTH REPORT ---")
            if data.get("status") == "SUCCESS":
                for agent in data.get("data", []):
                    status_color = "\033[92mONLINE\033[0m" if 'ONLINE' in agent['Status'] else "\033[91mCRITICAL\033[0m"
                    print(f"  > Agent: {agent['Agent']:<15} -> Status: {status_color}")
                return data
            else:
                print(f"\033[91m[API ERROR]: {data.get('message', 'Unknown Error')}\033[0m")
                return data

        except requests.exceptions.ConnectionError:
            print(f"\033[91m[CONNECTION FAILED]: Không thể kết nối đến server. Server đang offline hoặc sai địa chỉ.\033[0m")
        except Exception as e:
            print(f"\033[91m[UNEXPECTED ERROR]: {e}\033[0m")
        return None

# --- BỘ ĐIỀU KHIỂN CHẾ ĐỘ (MODE CONTROLLER) ---
if __name__ == "__main__":
    # ĐỊA CHỈ MÁY CHỦ
    LOCAL_SERVER = "http://localhost:8082"
    # THAY THẾ BẰNG IP VPS CỦA HUYNH SAU NÀY
    PUBLIC_VPS = "http://YOUR_VPS_IP_HERE:8082" 

    # CÁC LOẠI KEY
    LITE_KEY = "LITE-USER-DEMO-KEY"
    PRO_KEY = "PRO-BUSINESS-SECRET-KEY"
    
    # Mặc định chạy ở chế độ LOCAL
    target_server = LOCAL_SERVER

    # Kiểm tra xem có tham số dòng lệnh không
    if len(sys.argv) > 1 and sys.argv[1].lower() == 'public':
        target_server = PUBLIC_VPS
        print("\n\033[93m--- CHẾ ĐỘ KẾT NỐI CÔNG CỘNG (PUBLIC VPS) ---\033[0m")
    else:
        print("\n\033[92m--- CHẾ ĐỘ KIỂM TRA CỤC BỘ (LOCALHOST) ---\033[0m")

    # Kịch bản 1: Khách hàng LITE
    print("\n[SCENARIO 1] Khách hàng LITE kết nối...")
    lite_client = FAOSClient(base_url=target_server, api_key=LITE_KEY)
    lite_client.get_agent_health()
    
    # Kịch bản 2: Khách hàng PRO
    print("\n[SCENARIO 2] Khách hàng PRO kết nối...")
    pro_client = FAOSClient(base_url=target_server, api_key=PRO_KEY)
    pro_client.get_agent_health()

    print("\n\033[92m✅ Client đã sẵn sàng để phân phối cho khách hàng.\033[0m")
