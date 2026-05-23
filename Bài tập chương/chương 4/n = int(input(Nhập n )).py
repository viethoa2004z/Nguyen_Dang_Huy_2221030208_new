n = int(input("Nhập n: "))
dem = 0
i = 2

while i < n:
    if n % i != 0:
        i += 1
    else:
        dem += 1
        while n % i == 0:
            n = n // i

print("Kết quả dem:", dem)