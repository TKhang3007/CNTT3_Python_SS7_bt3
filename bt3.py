# Input
# Dữ liệu đầu vào là chuỗi:
# raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
# Kiểu dữ liệu: str
# Người dùng cũng nhập:
# Lựa chọn menu
# Mã nhân viên cần tìm

# Output
# Chương trình cần:

# Hiển thị dữ liệu gốc
# In bảng dữ liệu đã chuẩn hóa
# Tìm kiếm nhân viên theo ID
# Báo lỗi nếu nhập sai
# Giải pháp thực hiện:

# Dùng split("|") để tách từng nhân viên
# Dùng split(";") để tách thông tin
# Dùng:
# .strip() để xóa khoảng trắng
# .upper() để viết hoa
# .title() để viết hoa chữ cái đầu
# Dùng isdigit() để kiểm tra số điện thoại

# Thiết kế thuật toán (Pseudocode)
# Bắt đầu chương trình

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn 1:
#         In dữ liệu gốc

#     Nếu chọn 2:
#         Tách từng nhân viên
#         Chuẩn hóa dữ liệu
#         In kết quả

#     Nếu chọn 3:
#         Nhập mã nhân viên
#         Tìm kiếm và in kết quả

#     Nếu chọn 4:
#         Thoát

#     Nếu nhập sai:
#         Báo lỗi

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    choice = int(input("""\n\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): """))
    match choice:
        case 1:
            print(f"\nChuoi du lieu goc: {raw_data}")
        case 2:
            employees = raw_data.split("|")
            print(f"\n{'ID':<10} {'HỌ TÊN':<20} {'SỐ ĐIỆN THOẠI':<20} {'PHÒNG BAN'}")
            for emp in employees:
                info = emp.split(";")

                emp_id = info[0].strip().upper()
                full_name = info[1].strip().title()

                phone = info[2].strip().replace("-", "")

                department = info[3].strip().upper()

                # Kiểm tra số điện thoại
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                # In dữ liệu
                print(f"\n{emp_id:<10} {full_name:<20} {phone:<20} {department}")
        case 3:
            search_id = input("\nNhập mã nhân viên cần tìm: ")
            search_id = search_id.strip().upper()

            employees = raw_data.split("|")
            for emp in employees:
                info = emp.split(";")

                emp_id = info[0].strip().upper()
                full_name = info[1].strip().title()

                phone = info[2].strip().replace("-", "")

                department = info[3].strip().upper()

                # Kiểm tra số điện thoại
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                if emp_id == search_id:
                    print("\n===== THÔNG TIN NHÂN VIÊN =====")
                    print(f"ID: {emp_id}")
                    print(f"Họ tên: {full_name}")
                    print(f"Số điện thoại: {phone}")
                    print(f"Phòng ban: {department}")
                    break

            if emp_id != search_id:
                print("Không tìm thấy nhân viên")
        case 4:
            print("\nThoát chương trình")
            break
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")