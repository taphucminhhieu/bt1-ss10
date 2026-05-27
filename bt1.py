# Khởi tạo dữ liệu mẫu
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE =====")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    match choice:
        case "1":
            print(f"\n{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'SL':<5} | {'Đơn giá':<12} | {'Thành tiền':<12}")
            print("-" * 75)
            total_quantity = 0
            total_price = 0
            for item in cart_items:
                subtotal = item[2] * item[3]
                print(f"{item[0]:<10} | {item[1]:<25} | {item[2]:<5} | {item[3]:<12,} | {subtotal:<12,}")
                total_quantity += item[2]
                total_price += subtotal
            print("-" * 75)
            print(f"Tổng số lượng: {total_quantity} | Tổng tiền: {total_price:,} VND")

        case "2":
            try:
                pid = input("Nhập mã sản phẩm: ")
                name = input("Nhập tên sản phẩm: ")
                qty = int(input("Nhập số lượng: "))
                price = int(input("Nhập đơn giá: "))
                
                if qty <= 0 or price < 0:
                    print("Lỗi: Số lượng phải > 0 và đơn giá >= 0!")
                else:
                    found = False
                    for item in cart_items:
                        if item[0] == pid:
                            item[2] += qty
                            found = True
                            break
                    if not found:
                        cart_items.append([pid, name, qty, price])
                    print("Thao tác thành công!")
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ cho Số lượng/Đơn giá.")

        case "3":
            pid = input("Nhập mã sản phẩm cần cập nhật: ")
            try:
                new_qty = int(input("Nhập số lượng mới: "))
                if new_qty <= 0:
                    print("Lỗi: Số lượng phải > 0!")
                else:
                    found = False
                    for item in cart_items:
                        if item[0] == pid:
                            item[2] = new_qty
                            found = True
                            print("Cập nhật thành công!")
                            break
                    if not found:
                        print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")
            except ValueError:
                print("Lỗi: Số lượng phải là một số nguyên.")

        case "4":
            pid = input("Nhập mã sản phẩm muốn xóa: ")
            found = False
            for i, item in enumerate(cart_items):
                if item[0] == pid:
                    cart_items.pop(i)
                    found = True
                    print("Đã xóa sản phẩm thành công!")
                    break
            if not found:
                print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")