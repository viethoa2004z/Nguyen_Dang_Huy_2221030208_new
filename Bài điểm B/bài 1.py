n = int(input("Nhập n: "))

while n <= 0 or n >= 100:
    n = int(input("Nhập lại n: "))

a = []
for i in range(n):
    x = float(input(f"Nhập phần tử thứ {i+1}: "))
    a.append(x)

tong = 0
dem = 0

for x in a:
    if x > 0 and x < 1000:
        tong = tong + x
        dem = dem + 1

if dem > 0:
    print("Trung bình cộng là:", tong / dem)
else:
    print("Không có số thỏa điều kiện")