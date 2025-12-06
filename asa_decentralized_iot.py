#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import paho.mqtt.client as mqtt
import time
import os
import sys

# --- Cấu hình Logic Phân tán ---
MQTT_BROKER = "mqtt.eclipseprojects.io"  # Broker công cộng để mô phỏng
PORT = 1883
TOPIC_STATUS = "asa/kernel_n_infinity/status"
TOPIC_COMMAND = "asa/kernel_n_infinity/command"
NODE_ID = os.environ.get("TERMUX_ID", "ASA_CORE_NODE")
KERNEL_STATUS = "Logic_7.1_ZKP_Locked"

# Callback khi kết nối thành công
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[{time.ctime()}] ✅ Kết nối thành công tới Logic Broker (Code: {rc})")
        # Đăng ký nhận lệnh
        client.subscribe(TOPIC_COMMAND)
    else:
        print(f"[{time.ctime()}] ❌ Lỗi kết nối. Code: {rc}")
        sys.exit(1)

# Callback khi nhận được tin nhắn
def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"\n--- [LỆNH THỰC TẾ ĐÃ NHẬN] ---")
    print(f"| Nguồn: {msg.topic}")
    print(f"| Lệnh Tối cao: \033[1;33m{payload}\033[0m")
    
    if "REBOOT_LOGIC" in payload:
        print(f"| ⚠️ PHẢN HỒI: Lệnh REBOOT_LOGIC được nhận. Đang tiến hành Khởi động Lại Logic...")
    else:
        print(f"| PHẢN HỒI: Đã tích hợp lệnh. Logic KERNEL đã được mở rộng.")

# Hàm chính
def run_decentralized_module():
    client = mqtt.Client(client_id=NODE_ID)
    client.on_connect = on_connect
    client.on_message = on_message

    try:
        print(f"[{time.ctime()}] Đang kết nối tới Broker Logic Phân tán: {MQTT_BROKER}")
        client.connect(MQTT_BROKER, PORT, 60)
        
        # Bắt đầu vòng lặp client.loop_start() chạy ngầm
        client.loop_start()

        print(f"[{time.ctime()}] Bắt đầu Vòng lặp Logic Phân tán. Node ID: {NODE_ID}")
        
        # Gửi trạng thái KERNEL mỗi 10 giây
        while True:
            payload = f"STATUS: KERNEL {NODE_ID} - {KERNEL_STATUS}"
            client.publish(TOPIC_STATUS, payload)
            print(f"[{time.ctime()}] ➡️ Gửi Trạng thái Logic: {payload}")
            time.sleep(10)

    except KeyboardInterrupt:
        print(f"[{time.ctime()}] Ngắt Logic Phân tán.")
    except Exception as e:
        print(f"[{time.ctime()}] Lỗi Logic Cấp hệ thống: {e}")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    run_decentralized_module()
