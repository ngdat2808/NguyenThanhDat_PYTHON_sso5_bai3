so_luong_phong = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if so_luong_phong <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    for i in range(1, so_luong_phong + 1):
        print(f"\n--- Nhập thông tin cho Phòng học số {i} ---")
        so_hang = int(input(f"Nhập số hàng ghế của phòng {i}: "))
        so_ghe = int(input(f"Nhập số ghế trên mỗi hàng của phòng {i}: "))

        if so_hang > 10 or so_ghe > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        if so_hang <= 0 or so_ghe <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        print(f"Sơ đồ chỗ ngồi của Phòng học số {i}:")
        for hang in range(so_hang):
            for ghe in range(so_ghe):
                print("*", end="")
            print()