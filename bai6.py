import sys

def tim_so_lon_thu_hai():

    try:
        n = int(input("n = "))
    except ValueError:
        print("Vui lòng nhập một số nguyên.")
        return

    if n < 0:
        print("Số lượng phần tử không được nhỏ hơn 0")
        return
    elif n == 0:
        print("Mảng không có phần tử nào")
        return

    print("Nhập các phần tử (cách nhau bằng khoảng trắng):")
    try:
        arr = list(map(int, input().split()))
    except ValueError:
        print("Mảng chỉ được chứa các số nguyên.")
        return

    if len(arr) != n:
        print(f"Cảnh báo: Bạn đã nhập {len(arr)} phần tử thay vì {n} như đã khai báo.")
        n = len(arr) 

    if n < 2:
        print("Mảng không đủ phần tử để tìm số lớn thứ hai.")
        return

    max1 = -sys.maxsize - 1  
    max2 = -sys.maxsize - 1

    for x in arr:
        if x > max1:
            max2 = max1      
            max1 = x         
        elif x < max1 and x > max2:
            max2 = x         

    # In kết quả
    if max2 == -sys.maxsize - 1:
        print("Không tồn tại số lớn thứ hai (tất cả các phần tử bằng nhau)")
    else:
        print(max2)

if __name__ == "__main__":
    tim_so_lon_thu_hai()