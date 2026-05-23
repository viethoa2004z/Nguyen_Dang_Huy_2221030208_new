n = int(input("Nhập số cần kiểm tra: "))
S = 0

for i in range(1, n):
    if n % i == 0:
        S = S + i

if S == n:
    print(n, "là số hoàn hảo")
else:
    print(n, "không là số hoàn hảo")