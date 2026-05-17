import sys

try:
    n = int(input("n = "))
except ValueError:
    print("Vui lòng nhập một số nguyên!")
    sys.exit()

if n < 0:
    print("Số lượng phần tử không hợp lệ")
    sys.exit()
elif n == 0:
    print("Mảng không có phần tử")
    sys.exit()

mang = []
print("Nhập các phần tử (cách nhau bằng dấu cách hoặc nhập từng dòng):")

du_lieu = input("Nhập mảng: ").strip().strip('[]').replace(',', ' ')
mang = [float(x) for x in du_lieu.split()]

if len(mang) != n:
    print(f"Lưu ý: Bạn đã nhập {len(mang)} phần tử, không khớp với n = {n}")
    mang = mang[:n]

# 3. Duyệt và đếm số nguyên âm
dem = 0
for so in mang:
    if so < 0 and so.is_integer():
        dem += 1

print(dem)