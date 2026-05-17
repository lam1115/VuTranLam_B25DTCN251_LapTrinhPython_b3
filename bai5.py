import sys

try:
    n = int(input("n = "))
except ValueError:
    print("Vui lòng nhập một số nguyên hợp lệ!")
    sys.exit()

if n < 0:
    print("Số lượng phần tử không được âm")
    sys.exit()
elif n == 0:
    print("Mảng không có phần tử")
    sys.exit()


du_lieu = input("Nhập các phần tử: ").strip().strip('[]')
for ky_tu_thua in ["'", '"', ","]:
    du_lieu = du_lieu.replace(ky_tu_thua, " ")

mang = du_lieu.split()[:n]

tong = 0
co_so = False  

for phan_tu in mang:
    try:
        so = int(phan_tu)  
        tong += so
        co_so = True  
    except ValueError:
        pass  

if co_so:
    print(tong)
else:
    print("Không có phần tử nào là số")