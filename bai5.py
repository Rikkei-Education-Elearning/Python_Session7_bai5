# Input:
# - Số lượng phiếu đăng ký (int)
# - Chuỗi đăng ký theo định dạng:
#   Họ tên | Khóa học | Mã học viên | Email

# Output:
# - Thông tin đã chuẩn hóa
# - Mã xác nhận
# - Thông báo lỗi nếu dữ liệu không hợp lệ

# Giải pháp:
# - Nhập số lượng phiếu
# - Kiểm tra số lượng > 0
# - Tách dữ liệu bằng dấu |
# - Kiểm tra đủ 4 phần
# - Chuẩn hóa:
#   + Họ tên: title()
#   + Khóa học: title()
#   + Mã học viên: upper()
#   + Email: lower()
# - Kiểm tra email có chứa @
# - Kiểm tra mã học viên có độ dài >= 5
# - Tạo mã xác nhận

# Thuật toán:
# 1. Nhập số lượng phiếu.
# 2. Nếu số lượng không hợp lệ thì kết thúc.
# 3. Lặp theo số lượng phiếu.
# 4. Nhập chuỗi đăng ký.
# 5. Kiểm tra đủ 4 phần dữ liệu.
# 6. Chuẩn hóa thông tin.
# 7. Kiểm tra email.
# 8. Kiểm tra mã học viên.
# 9. In phiếu đã chuẩn hóa.

number_of_forms = int(input("Nhập số lượng phiếu đăng ký: "))

if number_of_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(number_of_forms):
        raw_data = input(f"\nNhập phiếu đăng ký thứ {i + 1}: ")

        data = raw_data.split("|")

        if len(data) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = data[0].strip().title()
        course_name = data[1].strip().title()
        student_id = data[2].strip().upper()
        email = data[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirmation_code = (
            student_id
            + "_"
            + course_name.upper().replace(" ", "-")
        )

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirmation_code}")