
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
store = 0 
all_price = 0 
while True:

    print("SHOPPEE CART MANAGEMENT SYSTEM")
    print("1.Xem chi tiết giỏ hành và tính tiền\n"+
          "2.Thêm sản phẩm mới / Cộng dồn số lượng\n" +
          "3.Cập nhật số lượng của một sản phẩm\n" +
          "4.Xóa sản phẩm khỏi giỏ hàng\n" +
          "5.Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1": 
            print("---Chi Tiết Giỏ Hàng---")
            print(f"{"STT":<5}| {"Mã SP":<8}| {"Tên Sản Phẩm":<20}| {"SL":<5}| {"Đơn Giá":<15}| {"Thành Tiền":<15}|")
            print("-"*75)
            
            for index, value in enumerate(cart_items,start = 0):
                store += cart_items[index]["number"] 
                full_price = cart_items[index]["number"] * cart_items[index]["price"]
                all_price += full_price
                print(f"{index + 1:<5}| {cart_items[index]["id"]:<8}| {cart_items[index]["name"]:<20}| {cart_items[index]["number"]:<5}| {cart_items[index]["price"]:<15}| {cart_items[index]["number"] * cart_items[index]["price"]:<15} ")
            print(f"=> Tổng số lượng trong giỏ là: {store}")
            print(f"=> Tổng tiền thanh toán là: {all_price}")
        case "2": 
            pro_id = input("Nhập mã sản phẩm mới: ")
            pro_name = input("Nhập tên sản phầm mới: ")
            while True:
                pro_number = (input("Nhập số lượng sản phẩm mới: "))
                if(pro_number.isdigit()):
                    pro_number =int(pro_number)
                    break
                else:
                    print("Nhập sai,Nhập không phải số")
 
            while True:
                pro_price = (input("Nhập đơn giá sản phẩm mới: "))
                if(pro_price.isdigit()):
                    pro_price =int(pro_price)
                    break
                else:
                    print("Nhập sai,Nhập không phải số")

            flag = False
            for index, value in enumerate(cart_items,start = 0):
                if (cart_items[index]["id"] ==  pro_id):
                    print("Mã sản phẩm này đã tồn tại, tiến hành cập nhật!")
                    cart_items[index]["number"] += pro_number 
                    flag = True
                    break
            if (flag == False):
                cart_items.append({
                    "id":pro_id ,
                    "name":pro_name ,
                    "number":pro_number ,
                    "price":pro_price
                    })  
                print("Đã thêm")

        case "3": 
            upd_id = input("Nhập mã sản phẩm cần cập nhật: ")
            while True:
                upd_number = (input("Nhập số lượng sản phẩm mới: "))
                if(upd_number.isdigit()):
                    upd_number =int(upd_number)
                    break
                else:
                    print("Nhập sai,Nhập không phải số")
            flag = False 
            for index, value in enumerate(cart_items,start = 0):
                if (cart_items[index]["id"] ==  upd_id):                   
                    cart_items[index]["number"] += upd_number 
                    print("Tiến hành cập nhật!")
                    flag = True
                    break
            if (not flag):
                    print("Không tìm thấy sản phẩm cần cập nhật")

        case "4": 
            del_id = input("Nhập mã sản phẩm cần xóa: ")
            flag = False 
            for index, value in enumerate(cart_items,start = 0):
                if (cart_items[index]["id"] ==  del_id):
                    del cart_items[index]
                    print("Đã xóa")
                    flag = True
                    break
            if (flag == False):
                    print("Không tìm thấy sản phẩm cần xóa")
        case "5": 
            print("Thoát chương trình")
            break
        case _: 
            print("Lựa chọn không hợp lệ")