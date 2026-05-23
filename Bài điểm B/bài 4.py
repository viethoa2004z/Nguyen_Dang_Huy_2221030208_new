a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

tong = a + b
tam = tong
max_cs = 0

while tam > 0:
    cs = tam % 10
    if cs > max_cs:
        max_cs = cs
    tam = tam // 10

print("Tổng =", tong)
print("Chữ số lớn nhất =", max_cs)