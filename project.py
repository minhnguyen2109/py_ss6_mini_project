laptop = 0  
phone = 0    
tablet = 0   

while True:
    print("\n========== MENU QUẢN LÝ KHO ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    chon = input("Mời bạn chọn chức năng (1-5): ")
    
    if chon == "1":
        print("\n------ BÁO CÁO TỒN KHO ------")
        print(f"Laptop ({laptop}): ", end="")
        for i in range(laptop):
            print("*", end="")
        print() 
        
        print(f"Điện thoại ({phone}): ", end="")
        for i in range(phone):
            print("*", end="")
        print()
        
        print(f"Máy tính bảng ({tablet}): ", end="")
        for i in range(tablet):
            print("*", end="")
        print()
        
    elif chon == "2":
        print("\n--- NHẬP KHO ---")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        loai = input("Chọn mặt hàng cần nhập (1-3): ")
        
        if loai == "1":
            while True:
                try:
                    so_luong = int(input("Nhập số lượng laptop cần nhập: "))
                    if so_luong >= 0:
                        laptop += so_luong
                        print(f"Đã nhập {so_luong} laptop. Tổng kho hiện tại: {laptop}")
                        break
                    else:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
        elif loai == "2":
            while True:
                try:
                    so_luong = int(input("Nhập số lượng điện thoại cần nhập: "))
                    if so_luong >= 0:
                        phone += so_luong
                        print(f"Đã nhập {so_luong} điện thoại. Tổng kho hiện tại: {phone}")
                        break
                    else:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
        elif loai == "3":
            while True:
                try:
                    so_luong = int(input("Nhập số lượng máy tính bảng cần nhập: "))
                    if so_luong >= 0:
                        tablet += so_luong
                        print(f"Đã nhập {so_luong} máy tính bảng. Tổng kho hiện tại: {tablet}")
                        break
                    else:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")
            
    elif chon == "3":
        print("\n--- XUẤT KHO ---")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        loai = input("Chọn mặt hàng cần xuất (1-3): ")
        
        if loai == "1":
            while True:
                try:
                    so_luong = int(input("Nhập số lượng laptop cần xuất: "))
                    if so_luong >= 0:
                        if so_luong <= laptop:
                            laptop -= so_luong
                            print(f"Đã xuất {so_luong} laptop. Tồn kho hiện tại: {laptop}")
                        else:
                            print("Không đủ hàng!")
                        break
                    else:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
        elif loai == "2":
            while True:
                try:
                    so_luong = int(input("Nhập số lượng điện thoại cần xuất: "))
                    if so_luong >= 0:
                        if so_luong <= phone:
                            phone -= so_luong
                            print(f"Đã xuất {so_luong} điện thoại. Tồn kho hiện tại: {phone}")
                        else:
                            print("Không đủ hàng!")
                        break
                    else:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
        elif loai == "3":
            while True:
                try:
                    so_luong = int(input("Nhập số lượng máy tính bảng cần xuất: "))
                    if so_luong >= 0:
                        if so_luong <= tablet:
                            tablet -= so_luong
                            print(f"Đã xuất {so_luong} máy tính bảng. Tồn kho hiện tại: {tablet}")
                        else:
                            print("Không đủ hàng!")
                        break
                    else:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")
            
    elif chon == "4":
        print("\n--- CẢNH BÁO HÀNG TỒN KHO THẤP ---")
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet} sản phẩm)")
        if laptop >= 10 and phone >= 10 and tablet >= 10:
            print("Tất cả các mặt hàng đều có tồn kho tốt (>=10).")
            
    elif chon == "5":
        print("Cảm ơn bạn đã sử dụng phần mềm. Tạm biệt!")
        break 
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")