cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True :
    Choice = int(input("""
SHOPEE CART MANAGEMENT SYSTEM
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
Mời bạn chọn chức năng (1-5):

"""))
    match Choice :
        case 5 :
            print("kết thúc chương trình")
            break
        case 1 :
            total_money = 0
            quanlity_money = 0
            print("chi tiết giỏ hàng")
            print(f"STT | MÃ SẢN PHẨM | SỐ LƯỢNG | ĐƠN GIÁ | THÀNH TIỀN")
            for index,item in enumerate (cart_items, start=1):
                 print(f"{index} | {item[0]} | {item[1]} | {item[2]} | {item[3]}")
                 total_money = item[3]*item[2]
                 quanlity_money += item[2]
                 print(f"total money : {total_money}")
                 print(f"quanlity money : {quanlity_money}")

        case 2:
            new_id = input("NHAP MA SAN PHAM MOI: ").upper()

            flag = False

            for item in cart_items:
                if new_id == item[0]:
                    print("SAN PHAM DA TON TAI")
                    add_quantity = int(input("NHAP SO LUONG CAN THEM: "))
                    item[2] += add_quantity
                    flag = True
                    break

            if not flag:
                print("SAN PHAM CHUA TON TAI")

                name_product = input("NHAP TEN SAN PHAM MOI: ")

                new_quantity = int(input("NHAP SO LUONG SAN PHAM MOI: "))
                while new_quantity <= 0:
                    new_quantity = int(input("SO LUONG PHAI > 0, NHAP LAI: "))

                new_price = int(input("NHAP DON GIA SAN PHAM MOI: "))
                while new_price <= 0:
                    new_price = int(input("DON GIA PHAI > 0, NHAP LAI: "))

                cart_items.append([
                    new_id,
                    name_product,
                    new_quantity,
                    new_price
                ])
                print("THEM SAN PHAM THANH CONG")

        case 3:
            update_id = input("NHAP MA SAN PHAM CAN CAP NHAT: ").upper()

            found = False

            for item in cart_items:
                if item[0] == update_id:
                    new_quantity = int(input("NHAP SO LUONG MOI: "))

                    while new_quantity <= 0:
                        new_quantity = int(input("SO LUONG PHAI > 0, NHAP LAI: "))

                    item[2] = new_quantity
                    print("CAP NHAT THANH CONG")
                    found = True
                    break

            if not found:
                print("KHONG TIM THAY SAN PHAM")        
        
        case 4:
                delete_id = input("NHAP MA SAN PHAM CAN XOA: ").upper()

                found = False

                for item in cart_items:
                    if item[0] == delete_id:
                        cart_items.remove(item)
                        print("XOA SAN PHAM THANH CONG")
                        found = True
                        break

                if not found:
                    print("KHONG TIM THAY SAN PHAM")
        
