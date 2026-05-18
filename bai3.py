print("=== TIẾP NHẬN BỆNH NHÂN ===")

name = input("Nhập họ tên bệnh nhân: ").strip().title()
ma_ba = input("Nhập mã bệnh án: ").strip().upper()
khoa = input("Nhập khoa/phòng khám: ").strip().title()
if name == "" or ma_ba == "" or khoa == "":
    print(" Lỗi: Không được để trống!")
else:
    print("\n--- KẾT QUẢ ---")
    print(f"Bệnh nhân: {name} – Mã BA: {ma_ba} – Chuyển tới: {khoa}")