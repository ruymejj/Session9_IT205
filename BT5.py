choice = ""
order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]
while True:
   print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====") 
   print("1. Hiển thị danh sách đơn hàng")
   print("2. Gán tài xế cho đơn hàng")
   print("3. Cập nhật trạng thái giao hàng")
   print("4. Hủy đơn hàng")
   print("5. Thoát chương trình")
   choice = input("Mời bạn chọn: ")
   match choice:
      case "1":
         if order_list == "":
            print("Đơn hàng hiện đang rỗng!")
            break
         print("Danh sách đơn hàng hiện tại: ")
         for i in range(len(order_list)):
            print(f"{i + 1}. {order_list[i]}")
      case "2":
            flag = False
            order_id = input("Nhập mã đơn hàng: ").upper()
            for i in range(len(order_list)):
               if order_id in order_list[i]:
                  flag = True
                  if "PENDING" in order_list[i]:
                     order_list[i] = order_list[i].replace("PENDING", "ASSIGNED")
                     print("Gán tài xế thành công")
                     break
            if flag == False:
                  print("Không tìm thấy đơn hàng!")         
      case "3":
            found = False
            order_id = input("Nhập đơn hàng cần tìm: ").upper()
            for index in range(len(order_list)):
               if order_id in order_list[index]:
                   found = True
                   if "PENDING" in order_list[index]:
                       print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                   elif "ASSIGNED" in order_list[index]:
                       order_list[index] = order_list[index].replace("ASSIGNED", "DELIVERING")
                   elif "DELIVERING" in order_list[index]:
                       order_list[index] = order_list[index].replace("DELIVERING", "COMPLETED")
                   elif "COMPLETED" in order_list[index]:
                      print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")

                   elif "CANCELLED" in order_list[index]:
                     print("Đơn hàng đã bị hủy, không thể cập nhật.")
                     break
      case "4":
           flag = False
           order_id = input("Nhập vào mã đơn hàng cần hủy: ")
           for index in range(len(order_list)):
               if order_id in order_list[index]:
                   flag = True
                   if "DELIVERING" in order_list[index]:
                       print("Đơn hàng đang được giao, không thể hủy.")
                   elif "PENDING" in order_list[index] or "ASSIGNED" in order_list[index]:
                       order_list[index] = order_list[index].replace("PENDING", "CANCELLED")
                       order_list[index] = order_list[index].replace("ASSIGNED", "CANCELLED")  
                   elif "COMPLETED" in order_list[index]:
                       print("Đơn hàng đã hoàn tất, không thể hủy.")
                   elif "CANCELLED" in order_list[index]:
                       print("Đơn hàng đã được hủy trước đó.")
                   break
           if flag == False:
               print('Không tìm thấy mã đơn hàng!')                 
      case "5":
         print("Thoát chương trình!")
         break
      case _:
         print("Lựa chọn không hợp lệ!")
            