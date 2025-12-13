import sys, os, time
def run_agent():
    try:
        port = 5000
        if "--port" in sys.argv:
            port_index = sys.argv.index("--port") + 1
            if port_index < len(sys.argv):
                port = int(sys.argv[port_index])
        print(f"Agent khởi động thành công trên Port: {port}. Đang chạy ngầm...")
        while True:
            time.sleep(10)
    except Exception as e:
        print(f"Agent lỗi: {e}", file=sys.stderr)
        sys.exit(1)
if __name__ == "__main__":
    run_agent()
