#ở bài này thì lỗi logic do không có luồng chặn lại cấu trúc điều kiện 
# sửa bằng cách thêm else để tách logic hoặc cao hơn là continue bỏ qua ddkien đó chạy sang nhân viên tiếp theo nếu có
#bài này sửa như sau 
print (" -- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT--")

# Vòng Lặp chạy dúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" -- Đang xu lý nhan vien số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong thang: "))

# Kiểm tra diều kiện
    if working_days == 0:
        print ("CANH BAO: Nhân viên nghi ca thang. Không xet duyet thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đa gui Email: Chuc mung nhan duoc", bonus_amount, "VND tien thuong!")

    print("Đa hoan tat qua trinh duyet thưong cho 3 nhan vien!")
