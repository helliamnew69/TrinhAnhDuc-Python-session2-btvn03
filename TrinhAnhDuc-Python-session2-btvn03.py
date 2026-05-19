ten = input("Nhap ten benh nhan: ").strip()
tuoi = int(input("Nhap tuoi benh nhan: "))

if ten == "" or tuoi < 0 or tuoi > 150:
    print("LOI: Ten khong hop le hoac tuoi nam ngoai pham vi con nguoi (0-150)!")

else:
    if tuoi < 6:
        ket_qua = "UU TIEN: Benh nhi - Chuyen phong kham Nhi"

    elif tuoi >= 80:
        ket_qua = "UU TIEN: Nguoi cao tuoi - Ho tro xe lan, chuyen phong Lao khoa"

    else:
        ket_qua = "KHAM THUONG: Lay so thu tu va cho tai sanh"

    print("\nPHIEU KHAM BENH DIEN TU")
    print("-----------------------")
    print("Ten:", ten)
    print("Tuoi:", tuoi)
    print("Ket qua:", ket_qua)