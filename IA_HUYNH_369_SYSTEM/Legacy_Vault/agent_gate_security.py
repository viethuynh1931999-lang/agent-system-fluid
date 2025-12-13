import sys
import base64
import os

PASS_FILE = "security_pass.txt"
DEFAULT_PASS = "123456"

def get_pass_path():
    """Trả về đường dẫn tuyệt đối đến file mật khẩu."""
    return os.path.join(os.getcwd(), PASS_FILE)

def setup_password():
    """Kiểm tra và thiết lập mật khẩu mặc định nếu chưa tồn tại."""
    pass_path = get_pass_path()
    if not os.path.exists(pass_path):
        try:
            with open(pass_path, 'w') as f:
                f.write(DEFAULT_PASS)
            return f"✅ TẠO MẬT KHẨU MẶC ĐỊNH: File {PASS_FILE} đã được tạo với mật khẩu '{DEFAULT_PASS}'."
        except Exception as e:
            return f"❌ LỖI TẠO MẬT KHẨU: {e}"
    return f"File mật khẩu {PASS_FILE} đã tồn tại."

def authenticate(input_pass):
    """Kiểm tra mật khẩu nhập vào."""
    pass_path = get_pass_path()
    if not os.path.exists(pass_path):
        return setup_password() # Thiết lập nếu chưa có
        
    try:
        with open(pass_path, 'r') as f:
            stored_pass = f.read().strip()
            
        if input_pass == stored_pass:
            return f"✅ XÁC THỰC THÀNH CÔNG! Chào mừng, Huynh. (Mật khẩu: {input_pass})"
        else:
            return "❌ XÁC THỰC THẤT BẠI! Mật khẩu không đúng."
            
    except Exception as e:
        return f"❌ LỖI ĐỌC MẬT KHẨU: {e}"

def encrypt_text(text):
    """Mã hóa base64 đơn giản."""
    encoded_bytes = base64.b64encode(text.encode('utf-8'))
    return encoded_bytes.decode('utf-8')

def decrypt_text(text):
    """Giải mã base64 đơn giản."""
    try:
        decoded_bytes = base64.b64decode(text.encode('utf-8'))
        return decoded_bytes.decode('utf-8')
    except Exception:
        return "Lỗi: Không thể giải mã văn bản này. Định dạng không hợp lệ."

def handle_security_command(args):
    """Xử lý các lệnh bảo mật chính."""
    
    # 1. Khởi tạo/kiểm tra mật khẩu
    setup_result = setup_password()
    print(setup_result)
    
    if len(args) < 2:
        return "Lỗi: Cần cú pháp: 'mã hóa <văn_bản>', 'giải mã <văn_bản_mã>' hoặc 'auth <mật_khẩu>'."
    
    action = args[0].lower()
    content = " ".join(args[1:])

    if action == "mã hóa" or action == "encrypt":
        return f"Văn bản gốc: {content}\nKết quả Mã hóa Base64: {encrypt_text(content)}"
    
    elif action == "giải mã" or action == "decrypt":
        return f"Văn bản mã hóa: {content}\nKết quả Giải mã Base64: {decrypt_text(content)}"
        
    elif action == "auth" or action == "authenticate":
        return authenticate(content)
        
    else:
        return "Lỗi: Lệnh bảo mật không hợp lệ. Chỉ chấp nhận 'mã hóa', 'giải mã', hoặc 'auth'."


if __name__ == "__main__":
    print("\n--- AGENT GATE SECURITY TẦNG 1: Bảo mật & Xác thực ---")
    if len(sys.argv) < 2:
        print("Sử dụng: python agent_gate_security.py <mã hóa | giải mã | auth> <tham số>")
        sys.exit(1)
    
    # sys.argv[1:] chứa tất cả các tham số sau tên script
    result = handle_security_command(sys.argv[1:])
    print(result)
    print("-------------------------------------------------------")
