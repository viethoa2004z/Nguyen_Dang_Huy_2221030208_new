n = int(input("Nhập n: "))

tong = 0
tam = n

while tam > 0:
    tong = tong + tam % 10
    tam = tam // 10

print("Tổng chữ số =", tong)

if tong % 3 == 0:
    print("Chia hết cho 3")
else:
    print("Không chia hết cho 3")