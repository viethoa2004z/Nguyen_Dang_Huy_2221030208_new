dToan = float(input("Mời bạn nhập điểm Toán: "))
dLy = float(input("Mời bạn nhập điểm Lý: "))
dHoa = float(input("Mời bạn nhập điểm Hóa: "))

DTB = (dToan + dLy + dHoa) / 3

if DTB < 5:
    print("Yếu")
elif DTB < 7:
    print("TB")
elif DTB < 9:
    print("Khá")
else:
    print("Giỏi")