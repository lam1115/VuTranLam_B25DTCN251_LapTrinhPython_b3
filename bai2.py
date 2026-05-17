du_lieu = input("Nhập các số nguyên (cách nhau bằng khoảng trắng): ").strip()

if not du_lieu:
    print("Không có số lớn nhất")
else:
    mang = [int(x) for x in du_lieu.split()]

    max_value = mang[0]
    max_index = 0

    for i in range(1, len(mang)):
        if mang[i] > max_value:
            max_value = mang[i]
            max_index = i

    print(f"Số lớn nhất: {max_value}")
    print(f"Vị trí: {max_index}")