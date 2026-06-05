
employee = [
   
]

while True:
    print("QUẢN LÝ NHÂN SỰ - STAFF MANAGER \n" +
          "1.Thêm nhân viên mới \n" + 
          "2.Danh sách nhân viên \n" +
          "3.Xóa nhân viên khỏi hệ thống \n" +
          "4.Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            while True:
                flag = True
                em_id = int(input("Nhập id của nhân viên: "))
                if (em_id <= 100):
                    print("Nhập id phải bắt đầu từ 101!")
                    flag = False
                elif(flag == True):
                    break
            while True:
                flag = True
                em_name = input("Nhập tên của nhân viên: ")
                if (em_name == ""):
                   print("Nhập tên khồn được để trống!")
                   flag = False
                elif(flag == True):
                 break
            while True:
                flag = True
                em_salary = int(input("Nhập mức lương cho nhân viên: "))
                if (em_salary < 0):
                    flag = False
                    print("Nhập sai nhập lại!")              
                elif(em_salary == ""):
                    flag = False
                    print("Lương nhân viên không được để trống!")
                elif(flag == True):
                    break
            employee.append({
                    "id":em_id,
                    "name":em_name ,
                    "salary":em_salary ,
                    })  
            print(f"Thêm Nhân Viên Mới Thành Công ID: {em_id}")
        case "2":
            print(f"{"ID":<10}| {"Tên Nhân Viên":<20}| {"Mức Lương":<15}")
            print("-" * 50)
            for index,value in enumerate(employee,start=0):
                 print(f"{index + 1:<5}| {employee[index]["id"]:<8}| {employee[index]["name"]:<20}| {employee[index]["salary"]:<5}|")
        case "3":
             del_id = input("Nhập mã sản phẩm cần xóa: ")
             flag = False 
             for index, value in enumerate(del_id,start = 0):
                if (del_id[index]["id"] ==  del_id):
                    del del_id[index]
                    print("Đã xóa")
                    flag = True
                    break
             if (flag == False):
                    print("Không tìm thấy sản phẩm cần xóa")
        case "4":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ")
            
            