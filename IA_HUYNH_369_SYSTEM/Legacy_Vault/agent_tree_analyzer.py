import os
import sys

def print_tree(startpath):
    """Mô phỏng lệnh tree bằng Python thuần."""
    print(f"\n--- CẤU TRÚC DỰ ÁN ({os.path.basename(startpath)}) (TẦNG 7) ---")
    
    PIPE = "│   "
    ELBOW = "└── "
    TEE = "├── "
    
    # Loại trừ các thư mục không cần thiết trong Termux
    EXCLUDE_DIRS = ['.git', '__pycache__', 'venv', 'Layer_9_Spirit'] 

    # Sử dụng os.walk để duyệt qua cấu trúc
    for root, dirs, files in os.walk(startpath):
        # Lọc các thư mục không mong muốn
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith('.')]
        
        level = root.replace(startpath, '').count(os.sep)
        indent = PIPE * level
        
        # 1. Vẽ thư mục hiện tại (Nếu không phải thư mục gốc)
        if root != startpath:
             folder_name = os.path.basename(root)
             # Xử lý prefix cho thư mục
             if level == 1:
                print(f"├── {folder_name}/")
             else:
                print(f"{indent[:-4]}{TEE}{folder_name}/")
            
        # 2. Vẽ file
        sub_indent = indent + PIPE
        
        for i, file_name in enumerate(files):
            if file_name.startswith('.'): continue
            
            # Tính toán nhánh
            connector = ELBOW if (i == len(files) - 1 and not dirs) else TEE
            
            # Nếu đang ở thư mục gốc, chỉ dùng connector
            if level == 0:
                 print(f"{connector}{file_name}")
            else:
                 print(f"{sub_indent[:-4]}{connector}{file_name}")
                 
    print("-----------------------------------")
    print("Phân tích Cấu trúc (Tầng 7) hoàn tất.")

if __name__ == "__main__":
    project_root = os.path.dirname(os.path.abspath(__file__)) 
    project_root = os.path.join(project_root, '..')
    print_tree(project_root)
