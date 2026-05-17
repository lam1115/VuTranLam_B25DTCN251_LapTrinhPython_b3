import math

def is_prime(n):
    """Hàm kiểm tra số nguyên tố"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def main():
    arr = []  

    while True:
        print("\n================== MENU ===================")
        print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
        print("2. In ra giá trị các phần tử đang quản lý")
        print("3. In ra giá trị các phần tử chẵn và tính tổng")
        print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
        print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
        print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
        print("7. Thêm một phần tử vào vị trí chỉ định")
        print("8. Thoát")
        print("============================================")
        
        choice = input("Lựa chọn của bạn: ")

        if choice == '1':
            try:
                n = int(input("Nhập số lượng phần tử n: "))
                if n <= 0:
                    print("Số lượng phần tử phải lớn hơn 0.")
                    continue
                
                arr = [] 
                for i in range(n):
                    val = int(input(f"Nhập phần tử thứ {i}: "))
                    arr.append(val)
                print("Đã nhập mảng thành công!")
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")

        elif choice == '2':
            if not arr:
                print("Mảng đang rỗng. Vui lòng chọn 1 để nhập dữ liệu.")
            else:
                print("Các phần tử đang quản lý trong mảng:")
                print(arr)

        elif choice == '3':
            if not arr:
                print("Mảng đang rỗng.")
            else:
                even_elements = [x for x in arr if x % 2 == 0]
                print("Các phần tử chẵn:", even_elements)
                print("Tổng các phần tử chẵn:", sum(even_elements))

        elif choice == '4':
            if not arr:
                print("Mảng đang rỗng.")
            else:
                print(f"Giá trị lớn nhất (Max): {max(arr)}")
                print(f"Giá trị nhỏ nhất (Min): {min(arr)}")

        elif choice == '5':
            if not arr:
                print("Mảng đang rỗng.")
            else:
                prime_elements = [x for x in arr if is_prime(x)]
                print("Các phần tử là số nguyên tố:", prime_elements)
                print("Tổng các số nguyên tố:", sum(prime_elements))

        elif choice == '6':
            if not arr:
                print("Mảng đang rỗng.")
            else:
                try:
                    target = int(input("Nhập số cần thống kê: "))
                    count = arr.count(target)
                    print(f"Số {target} xuất hiện {count} lần trong mảng.")
                except ValueError:
                    print("Vui lòng nhập một số nguyên.")

        elif choice == '7':
            if not arr:
                print("Mảng đang rỗng. Hãy nhập mảng trước khi thêm phần tử.")
            else:
                try:
                    val = int(input("Nhập giá trị phần tử muốn thêm: "))
                    pos = int(input(f"Nhập vị trí chỉ định muốn thêm (từ 0 đến {len(arr)}): "))
                    
                    if 0 <= pos <= len(arr):
                        arr.insert(pos, val)
                        print("Thêm phần tử thành công!")
                    else:
                        print("Vị trí vượt quá phạm vi của mảng.")
                except ValueError:
                    print("Dữ liệu nhập vào không hợp lệ.")

        elif choice == '8':
            print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break
        
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 8.")

if __name__ == "__main__":
    main()