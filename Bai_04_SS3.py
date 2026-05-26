# Phân tích
# Input/Output:

# Input: HR nhập số lượng nhân sự mới trong tháng -> kiểu int.

# Output:
# Nếu nhập số ≤ 0 -> báo lỗi và yêu cầu nhập lại.
# Nếu nhập số > 0 -> in thông báo thành công và kết thúc chương trình.
# Giải pháp tạo vòng lặp bắt nhập lại:

# Giải pháp A – While True + break:
# while True:
#     number = int(input("Nhập số lượng: "))
#     if number > 0:
#         print("Thành công")
#         break
#     else:
#         print("Lỗi, nhập lại")

# Giải pháp B – While với điều kiện:
# number = 0
# while number <= 0:
#     number = int(input("Nhập số lượng: "))
#     if number <= 0:
#         print("Lỗi, nhập lại")
# print("Thành công")


# Chốt lựa chọn:  
# Giải pháp A vì ngắn gọn, dễ đọc, dễ bảo trì

# Triển khai code Python
print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
while True:
    number_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    if number_input.isdigit():
        new_employees = int(number_input)

        if new_employees > 0:
            print("[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho", new_employees, "nhân sự mới!")
            print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
            break
        else:
            print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
    else:
        print("[LỖI] Dữ liệu không hợp lệ! Vui lòng nhập một số nguyên.\n")
