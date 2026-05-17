import sys

try:
    n = int(input("n = "))
except ValueError:
    print("Vui lòng nhập một số nguyên hợp lệ!")
    sys.exit()

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
    sys.exit()
elif n == 0:
    print("Không phải dãy số fibonacci")
    sys.exit()

du_lieu = input("Nhập các phần tử của mảng: ").strip().strip('[]')
du_lieu = du_lieu.replace(',', ' ')
mang = [int(x) for x in du_lieu.split()][:n]

la_fibonacci = True

if n == 1 and mang[0] != 0:
    la_fibonacci = False
elif n >= 2 and (mang[0] != 0 or mang[1] != 1):
    la_fibonacci = False
else:

    for i in range(2, len(mang)):
        if mang[i] != mang[i-1] + mang[i-2]:
            la_fibonacci = False
            break  

if la_fibonacci:
    print("Là dãy số fibonacci")
else:
    print("Không phải dãy số fibonacci")