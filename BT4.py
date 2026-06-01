choice = ""
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
   print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====") 
   print("1. Hiển thị danh sách đơn hàng")
   print("2. Cập nhật danh sách đơn hàng")
   print("3. Thống kê đơn hàng theo trạng thái")
   print("4. Thoát chương trình")
   choice = input("Mời bạn chọn: ")
   match choice:
      case "1":
         print("Danh sách đơn hàng hiện tại: ")
         for i in range(len(order_list)):
            print(f"{i + 1}. {order_list[i]}")
      case "2":
        print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
        print("1 Thêm đơn hàng mới")
        print("2. Sửa đơn hàng theo vị trí")
        print("3. Xóa đơn hàng theo vị trí")
        print("4. Quay lại menu chính")
        chosse = input("Mời bạn chọn: ")
        match chosse:
           case "1":
              new_id_orders = input("Nhập mã đơn hàng: ").strip().upper()
              new_status = input("Nhập trạng thái đơn: ").strip().upper()
              new_order = new_id_orders +  " - " + new_status
              order_list.append(new_order)
              print("--> Thêm thành công")

           case "2":
              flag = True
              index_update = int(input("Nhập vào vị trí cần sửa: "))
              for index in range(len(order_list)):
                 if index_update == index + 1:
                    update_id = input("Nhập vào id đơn hàng: ").strip().upper()
                    update_status = input("Nhập vào trạng thái: ").strip().upper()
                    new_order_update = " - ".join([update_id,update_status])
                    order_list[index] = new_order_update 
                    flag = False    
                    break
                 
              if flag == True:
                    print("không tìm thấy id cần sửa!")
           case "3":
              flag = False
              index_delete = int(input("Nhập vào vị trí cần xóa: "))
              for index in range(len(order_list)):
                 if index_delete == index + 1:
                    result = order_list.pop(index)
                    print(f'Đơn hàng vừa bị xóa: {result}')
                    flag = True
                    break
              if flag == False:
                 print("Vị trí không hợp lệ!")
           case "4":
              print('Cảm ơn bạn đã sử dụng tính năng')
              break
           case _:
              print("lựa chọn không hợp lệ!")
              
      case "3":
         check_order = input("Nhập vào id cần xóa: ").strip().upper()
         if check_order in order_list:
            order_list.remove(check_order)
            print("Xóa thành công")
         else:
            print("Không tìm thấy mã đơn hàng cần xóa.")
            break
      case "4":
         print("Thoát chương trình!")
         break
      case _:
         print("Lựa chọn không hợp lệ!")
            