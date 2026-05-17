import sys

try:
    n = int(input("n = "))
except ValueError:
    print("Vui lòng nhập một số nguyên!")
    sys.exit()

if n <= 0:
    print("Không có ký tự số")
    sys.exit()

du_lieu = input("Nhập các ký tự: ").strip().strip('[]')

for ký_tự_thừa in ["'", '"', ","]:
    du_lieu = du_lieu.replace(ký_tự_thừa, " ")

mang_ky_tu = du_lieu.split()


mang_ky_tu = mang_ky_tu[:n]


ket_qua = [char for char in mang_ky_tu if char.isdigit()]


if len(ket_qua) > 0:
    print(*(ket_qua))
else:
    print("Không có ký tự số")