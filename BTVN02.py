#bonus_amount = working_days * 200000
 #print("-> Đã gửi Email: Chúc mừng...", bonus_amount, ...)
# được đặt ở ngoài khối if (thẳng hàng với lệnh if chứ không thụt lề vào trong), nên Python hiểu đây là các lệnh chung mà bất kỳ nhân viên nào cũng phải chạy.Kết quả là máy tính vẫn lấy $0 \times 200.000 = 0$ và hồn nhiên in tiếp dòng lệnh gửi email chúc mừng nhận 0 VNĐ.
 
 # Cách 1 : Sử dụng từ khóa continue 
print ("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT----")

for employee_number in range(1,4):
    print(f"---Đang xử lý nhân viên số {employee_number}---")
    working_days=int(input("Nhập số ngày công trong tháng:"))
    
    if working_days==0:
        print("\n Cảnh báo :Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("-"*45+"\n")
        continue #
    bonus_amount = working_days * 200000
    print(f"-> Đã gửi Email: Chúc mừng nhận được {bonus_amount:,} VNĐ tiền thưởng!")
    print("-" * 45 + "\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

# Cách 2 : Sử dụng cấu trúc if-else 
print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print(f"--- Đang xử lý nhân viên số {employee_number} ---")
    
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        # Chỉ khi ngày công khác 0 thì mới chạy khối lệnh này
        bonus_amount = working_days * 200000
        print(f"-> Đã gửi Email: Chúc mừng nhận được {bonus_amount:,} VNĐ tiền thưởng!")
        
    print("-" * 45 + "\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")