# 1
# lỗi logic là đkien if chỉ in ra cảnh báo nhưng k ngăn chặn đc việc code tiếp tục chạy để xử lsi các luồng logic khác
# vde: if trong vòng lăph ch xử lí đc đầy đủ các trg hợp sai đkien

# 2
print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):

    print("--- Đang xử lý nhân viên số", employee_number, "---")

    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét thưởng.")
    else:
        bonus_amount = working_days * 200000

        print("-> Đã gửi Email: Chúc mừng nhận được",
              bonus_amount, "VND tiền thưởng!")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")