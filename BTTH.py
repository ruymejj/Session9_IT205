branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
# (Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] 
# (True là Đạt chỉ tiêu, False là Không đạt)
choice = ""
while True:
    print("==================== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====================")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("===============================================================================")
    choice = input("Nhập lựa chọn của bạn(1-4): ")
    match choice:
        case "1":
            
            sum = 0 
            print("=======================================BÁO CÁO DOANH THU TỔNG HỢP =====================================")
            print("TÊN CƠ SỞ                                | DOANH THU                             | TRẠNG THÁI")
            print("=======================================================================================================")
            for i in range(len(branch_names)):
                    status = "Đạt" if target_achieved[i] else "Không đạt"
                    print(f"{branch_names[i]}               | {daily_revenues[i]}                   | {status} ")
                    sum += daily_revenues[i] 
            print(f"TỔNG DOANH THU TOÀN VÙNG: {sum} VNĐ")
        case "2":
              min = 0
              max = 0
              max_index = 0
              min_index = 0
              for i in range(len(branch_names)):
                    print(daily_revenues[i])
                    if i == 0:
                        min = daily_revenues[i]
                    if daily_revenues[i] > max:
                            max = daily_revenues[i]
                            max_index = i
                    if daily_revenues[i] < min:
                            min = daily_revenues[i]
                            min_index = i
              print(f"Cơ sở có doanh thu cao nhất: {branch_names[max_index]} VNĐ")     
              print(f"Cơ sở có doanh thu Thấp nhất: {branch_names[min_index]} VNĐ")     
        case "3":
               failed_branches = []
               for i in range(len(branch_names)):
                     if target_achieved[i] == False:
                        failed_branches.append(branch_names[i])
               print("DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC")
               print(failed_branches)
        case "4":
            print("Cảm ơn bạn đã sử dụng tính năng")
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại!")