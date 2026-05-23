ma = int(input("Mời bạn nhập mã: "))

match ma:
    case 1:
        print("Kinh")
    case 2:
        print("Tày")
    case 3:
        print("Nùng")
    case 4:
        print("Thái")
    case _:
        print("Khơ me")