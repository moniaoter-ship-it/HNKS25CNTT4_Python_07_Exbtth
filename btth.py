raw_input = "   nGuyen vaN aN  ;  2004   "

while True:

    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("Dữ liệu gốc:")
        print(raw_input)

    elif choice == "2":
        info = raw_input.split(";")
        name = info[0].strip().title()
        birth_year = int(info[1].strip())
        age = 2026 - birth_year
        print("Họ tên:", name)
        print("Tuổi:", age)

    elif choice == "3":
        info = raw_input.split(";")
        name = info[0].strip().title()
        birth_year = info[1].strip()
        words = name.split()
        first_name = words[0]
        middle_name = words[1]
        last_name = words[2]

        email = (
            first_name[0]
            + middle_name[0]
            + last_name
        ).lower() + "@company.com"
        member_id = last_name.upper() + birth_year[-2:]

        print("\n===== THẺ THÀNH VIÊN =====")
        print(f"Họ tên : {name}")
        print(f"Email  : {email}")
        print(f"Mã ID  : {member_id}")
        print("==========================")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")