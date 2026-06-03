cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("""
================================================
         SHOPEE CART MANAGEMENT SYSTEM
================================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
================================================
          """)
    choice = input('Mời bạn chọn chức năng (1-5): ')
    while not choice.isdigit():
        print('Không hợp lệ! Vui lòng nhập số')
        choice = input('Mời bạn chọn chức năng (1-5): ')
    choice = int(choice)
    match choice:
        case 1:
            stt = 0
            total_quantity = 0
            total_price = 0
            if len(cart_items) == 0:
                print('Không có sản phẩm nào')
            else:
                print(f"| {'STT':^10} | {'Mã SP':<20} | {'Tên Sản Phẩm':^30} | {'SL':^10} | {'Đơn giá':^10} | {'Thành Tiền':^10}")
                for item in cart_items:
                    stt += 1
                    total_quantity += item['number']
                    price = item['number'] * item['price']
                    print(f"| {stt:^10} | {item['id']:<20} | {item['name']:^30} | {item['number']:^10} | {item['price']:^10} | {price:^10}")
                    total_price += price
                print(f'=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}')
                print(f'=> TỔNG TIỀN THANH TOÁN: {total_price}')
            
        case 2:
            print('Nhập thông tin sản phẩm')
            while True:
                flag = True
                found = None
                cart_id = input('Mã sản phẩm: ').strip()
                if cart_id == '':
                    print('ID không được để trống')
                    continue

                for item in cart_items:
                    if cart_id == item.get('id'):
                        print('Sản phẩm đã tồn tại')
                        found = item
                        break
                
                if found:
                    while True:
                        cart_number = int(input('Số lượng thêm: '))
                        if cart_number < 0:
                            print('Lỗi! Số lượng không thể bé hơn 0')
                            continue
                        else:
                            break

                    found['number'] += cart_number
                    flag = False
                    break

                
                cart_name = input('Tên sản phẩm: ')
                if cart_name == '':
                    print('Tên sản phẩm không được để trống')
                    continue

                while True:
                    cart_number = int(input('Số lượng: '))
                    if cart_number < 0:
                        print('Lỗi! Số lượng không thể bé hơn 0')
                        continue
                    else:
                        break

                
                while True:
                    cart_price = int(input('Đơn giá: '))
                    if cart_price < 0:
                        print('Lỗi! Đơn giá không thể bé hơn 0')
                        continue
                    else:
                        break

                if flag :
                    cart_items.append({"id": cart_id,
                        "name": cart_name, 
                        "number": cart_number, 
                        "price": cart_price})
                    break
        case 3:
            update_id = input('Nhập mã sản phẩm cần thay đổi: ')
            for item in cart_items:
                if update_id == item['id']:
                    while True:
                        update_quantity = int(input('Nhập số lượng thay đổi: '))
                        if update_quantity < 0:
                            print('Lỗi! Số lượng không thể bé hơn 0')
                            continue
                        else:
                            item['number'] = update_quantity
                            break
                else:
                    print('Không tìm thấy mã sản phẩm')
            
        case 4:
            delete_id = input('Nhập mã sẩn phẩm muốn xóa: ');
            for item in cart_items:
                if delete_id == item['id']:
                    cart_items.remove(item)
                    print('Đã xóa sản phẩm')
                else:
                    print('Không tìm thấy mã sản phẩm')
        case 5:
            print('Thoát chương trình!')
            break
        case _:
            print('Lựa chọn không hợp lệ')
            continue