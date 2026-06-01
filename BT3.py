choice = ""
order_list = ["GE001", "GE002", "GE003"]
while True:
   print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====") 
   print("1. Hiển thị danh sách đơn hàng")
   print("2. Thêm đơn hàng mới")
   print("3. Xóa đơn hàng theo mã")
   print("4. Thoát chương trình")
   choice = input("Mời bạn chọn: ")
   match choice:
      case "1":
         print("Danh sách đơn hàng hiện tại: ")
         for i in range(len(order_list)):
            print(f"{i + 1}. {order_list[i]}")
      case "2":
         id_order = input("Nhập mã đơn hàng: ").strip().upper()
         order_list.append(id_order)
         print("--> Nhập đơn thành công <3")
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
            