#!/bin/bash
# Thiết lập tên file sao lưu cuối cùng
AGENT_ARCHIVE="FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204071239.tar.gz"
echo -e "\n--- [ BƯỚC 1: CÀI ĐẶT LẠI CÔNG CỤ CỐT LÕI VÀ GIT ] ---"
pkg update -y && pkg install -y tar nodejs-lts git
echo -e "\n--- [ BƯỚC 2: CẤP QUYỀN TRUY CẬP LƯU TRỮ (NẾU CẦN) ] ---"
termux-setup-storage
echo -e "\n--- [ BƯỚC 3: TÌM VÀ SAO CHÉP ARCHIVE VÀO THƯ MỤC GỐC ] ---"
# Tìm kiếm file Archive và sao chép nó vào $HOME
find ~/storage/downloads/ -name "$AGENT_ARCHIVE" -exec cp {} $HOME/ \;
# Kiểm tra xem file đã được sao chép chưa
if [ ! -f "$HOME/$AGENT_ARCHIVE" ]; then     echo -e "❌ LỖI KHÔI PHỤC: Không tìm thấy $AGENT_ARCHIVE trong thư mục Downloads. Vui lòng kiểm tra lại vị trí file.";     exit 1; fi
echo -e "\n--- [ BƯỚC 4: GIẢI NÉN VÀ KHÔI PHỤC AGENT V409 ] ---"
# Giải nén file Golden Core
tar -xzvf $AGENT_ARCHIVE -C $HOME
echo "✅ Agent V409 đã được khôi phục thành công."
echo -e "\n--- [ BƯỚC 5: CẤP QUYỀN THỰC THI VÀ CÀI ĐẶT PM2 ] ---"
chmod +x $HOME/*.sh
npm install -g pm2
echo "✅ PM2 đã được cài đặt và các Module Lõi đã sẵn sàng thực thi."
echo -e "\n--- [ BÁO CÁO TRẠNG THÁI CUỐI CÙNG ] ---"
ls -l main.sh decision_core.sh
# Chạy thử Agent để xác nhận
./main.sh
#!/bin/bash
# Tên file cần tìm
AGENT_ARCHIVE="FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204071239.tar.gz"
echo -e "\n--- [ BƯỚC KHÔI PHỤC MẠNH MẼ: TÌM VÀ GIẢI NÉN ] ---"
# 1. Quét tất cả các thư mục lưu trữ (shared, downloads, documents)
FILE_PATH=$(find ~/storage/ -name "$AGENT_ARCHIVE" -print -quit)
if [ -z "$FILE_PATH" ]; then     echo -e "❌ LỖI TRUY VẾT CRITICAL: Không thể tìm thấy $AGENT_ARCHIVE ở bất kỳ đâu trong bộ nhớ được kết nối. Vui lòng kiểm tra thủ công!";     exit 1; fi
pkg update -y && pkg install -y tar termux-api
termux-setup-storage
find ~/storage/downloads/ -name "FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204052058.tar.gz" -exec cp {} $HOME/ \;
cd $HOME
tar -xzvf FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204052058.tar.gz
bash restore.sh FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204052058.tar.gz
find
~/storage/downloads/
echo "Kiểm tra thư mục Downloads (Tải về):"
ls -a ~/storage/downloads/ | grep "GOLDEN_CORE"
echo -e "\nKiểm tra thư mục DCIM (Ảnh):"
ls -a ~/storage/dcim/ | grep "GOLDEN_CORE"
echo -e "\nKiểm tra thư mục Documents (Tài liệu):"
ls -a ~/storage/documents/ | grep "GOLDEN_CORE"
# 1. BÁO CÁO TRẠNG THÁI HIỆN TẠI (AGENT A)
echo -e "\n--- KIỂM TRA TRẠNG THÁI HIỆN TẠI PM2 ---"
pm2 status
# 2. KIỂM TRA FILE SLAVE AGENT PYTHON
SLAVE_AGENT_FILE="agent_api.py" # Giả định các Slave dùng chung Agent API file với tham số Port khác nhau
if [ -f "$SLAVE_AGENT_FILE" ]; then     echo -e "\n[ ⚙️ BẮT ĐẦU: TRIỂN KHAI 4 SLAVE AGENT (B, C3, D4, E5) ]";     
    pm2 start python $SLAVE_AGENT_FILE --name AgentB --max-restarts 5 -- --port 5001;     
    pm2 start python $SLAVE_AGENT_FILE --name AgentC3 --max-restarts 5 -- --port 5002;     
    pm2 start python $SLAVE_AGENT_FILE --name AgentD4 --max-restarts 5 -- --port 5003;     
    pm2 start python $SLAVE_AGENT_FILE --name AgentE5 --max-restarts 5 -- --port 5004;      echo -e "\n✅ 4 Agent Slave ĐÃ ĐƯỢC KHỞI ĐỘNG VÀ ĐẶT TÊN."; else     echo -e "\n⚠️ THÔNG BÁO: Không tìm thấy file Python Master/Slave ($SLAVE_AGENT_FILE). Vui lòng kiểm tra lại."; fi
# 3. BÁO CÁO TRẠNG THÁI CUỐI CÙNG (5/5 AGENT)
echo -e "\n--- BÁO CÁO TRẠNG THÁI MẠNG LƯỚI 5 AGENT (FINAL P2P STATUS) ---"
pm2 status
pkg update -y && pkg install -y tar termux-api
termux-setup-storage
#!/bin/bash
# Thiết lập Biến môi trường
AUTHOR_NAME="NGUYỄN VIỆT HUỲNH"
AGENT_VERSION="V409"
CORE_STATUS="DECA-CORE_SYNAPTIC"
TIMESTAMP_FILE=$(date "+%Y%m%d%H%M%S")
AGENT_BACKUP_NAME="FAN_GOLDEN_CORE_${CORE_STATUS}_${TIMESTAMP_FILE}.tar.gz"
echo -e "\n--- BẮT ĐẦU ĐÓNG GÓI BẢO VỆ CỐT LÕI VÀNG ---"
echo -e "Tác giả: $AUTHOR_NAME | Phiên bản: $AGENT_VERSION"
# Nén tất cả các file Lõi và file chính thành một Archive
tar -czvf $AGENT_BACKUP_NAME main.sh *.sh cron_daemon.log agent_trace.log .agent_run_flag 2>/dev/null
echo -e "\n[ ✅ ĐÓNG GÓI HOÀN TẤT ]"
echo -e "SAO LƯU THÀNH CÔNG: ${BOLD}$AGENT_BACKUP_NAME${RESET}"
.tar.gz
$HOMR
# 1. Giải nén (Khôi phục các file Agent vào thư mục hiện tại)
tar -xzvf FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204071239.tar.gz
# 2. Kiểm tra các file đã được khôi phục chưa
ls -l main.sh decision_core.sh
pm2
# Cài đặt Node.js và NPM
pkg install -y nodejs npm
# Cài đặt PM2 toàn cục
npm install -g pm2
pkg update -y && pkg install -y tar nodejs-lts python git
~
# Tên file cần giải nén
AGENT_ARCHIVE="FAN_GOLDEN_CORE_DECA-CORE_SYNAPTIC_20251204071239.tar.gz"
echo -e "\n--- BẮT ĐẦU KHÔI PHỤC AGENT V409 ---"
# Kiểm tra xem file Archive có tồn tại trong thư mục hiện tại không
if [ -f "$AGENT_ARCHIVE" ]; then
    tar -xzvf "$AGENT_ARCHIVE" -C $HOME;     echo "✅ Agent V409 đã được giải nén thành công."; else     echo "❌ LỖI KHÔI PHỤC: Không tìm thấy file Archive ($AGENT_ARCHIVE) trong thư mục hiện tại. Vui lòng kiểm tra lại."; fi
# Cấp quyền thực thi cho các script (bỏ qua lỗi nếu chưa có file)
chmod +x $HOME/*.sh 2>/dev/null
# Kiểm tra các file Lõi chính
echo -e "\n--- BÁO CÁO TRẠNG THÁI KHÔI PHỤC LÕI ---"
ls -l main.sh decision_core.sh
# Cài đặt PM2 toàn cục
npm install -g pm2
echo "✅ PM2 đã được cài đặt."
# Chạy thử Agent để xác nhận hoạt động của các Lõi
echo -e "\n--- CHẠY THỬ AGENT V409 ---"
./main.sh
echo -e "\n--- [ BƯỚC KHỞI ĐỘNG LẠI CHUẨN XÁC ] ---"
# 1. Chắc chắn cấp quyền thực thi cho tất cả các Module Lõi Shell
chmod +x $HOME/*.sh 2>/dev/null
echo "✅ Cấp quyền thực thi hoàn tất."
# 2. Khởi động lại Shell để PM2 được nhận diện
# Lệnh này sẽ yêu cầu bạn mở lại Termux.
# EXIT, sau đó MỞ LẠI Termux.
echo "⚠️ VUI LÒNG GÕ 'exit', ĐÓNG VÀ MỞ LẠI TERMUX ĐỂ CẬP NHẬT PM2."
exit
bash: ./main.sh: No such file or directory
echo -e "\n--- [ BƯỚC KHỞI ĐỘNG LẠI CHUẨN XÁC ] ---"
# 1. Chắc chắn cấp quyền thực thi cho tất cả các Module Lõi Shell
chmod +x $HOME/*.sh 2>/dev/null
echo "✅ Cấp quyền thực thi hoàn tất."
# 2. Khởi động lại Shell để PM2 được nhận diện
# Lệnh này sẽ yêu cầu bạn mở lại Termux.
# EXIT, sau đó MỞ LẠI Termux.
echo "⚠️ VUI LÒNG GÕ 'exit', ĐÓNG VÀ MỞ LẠI TERMUX ĐỂ CẬP NHẬT PM2."
exit
