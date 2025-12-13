import sys

def bubble_sort(arr):
    """Thực hiện thuật toán Bubble Sort trên danh sách đã cho."""
    n = len(arr)
    # Lặp qua tất cả các phần tử trong danh sách
    for i in range(n):
        # Lần lặp i sẽ đặt phần tử lớn nhất vào vị trí cuối cùng
        # n - i - 1 là vì các phần tử cuối cùng đã được sắp xếp
        for j in range(0, n - i - 1):
            # So sánh các phần tử liền kề
            if arr[j] > arr[j + 1]:
                # Hoán đổi vị trí
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def run_sort(input_list):
    """Chuẩn bị đầu vào, chạy sắp xếp, và in kết quả."""
    print("\n--- QUANTUM LOGIC TẦNG 9: Thuật toán Sắp xếp (Bubble Sort) ---")
    
    # 1. Chuyển đổi chuỗi thành danh sách số
    try:
        data = [int(item) for item in input_list]
    except ValueError:
        return "Lỗi: Đầu vào phải là danh sách các số nguyên, cách nhau bằng khoảng trắng."

    print(f"Danh sách gốc: {data}")

    # 2. Sắp xếp
    sorted_data = bubble_sort(data)

    return f"Danh sách đã sắp xếp: {sorted_data}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Sử dụng: python asa_quantum_logic.py <số_1> <số_2> ...")
        sys.exit(1)
    
    # sys.argv[1:] chứa tất cả các tham số sau tên script (các số)
    result = run_sort(sys.argv[1:])
    print(result)
    print("---------------------------------------------------------------")
