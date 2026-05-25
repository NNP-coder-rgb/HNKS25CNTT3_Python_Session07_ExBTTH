option = 0
raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026

while option != 4:
    print('===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====')
    print('1. Hiển thị chuỗi dữ liệu gốc')
    print('2. Chuẩn hóa Họ tên và tính Tuổi')
    print('3. Tạo Mã ID và Email tự động')
    print('4. Thoát chương trình')
    print('=====================================')

    option = int(input('Nhập lựa chọn của bạn (1-4): '))

    match option:
        case 1:
            print('Chuỗi dữ liệu gốc hiện tại: ')
            print(raw_input)
        case 2:
            full_name = ""
            birth_year = 0
            new_raw = raw_input.split(";")
            for i in range(0,2):
                full_name = new_raw[0]
                birth_year = new_raw[1]
            full_name = full_name.strip()
            birth_year = int(birth_year.strip())

            full_name = full_name.title()

            age = current_year - birth_year

            print('\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:')
            print(f'- Họ và tên: {full_name}')
            print(f'- Tuổi hiện tại: {age} tuổi\n')
        case 3:
            first_name = ""
            last_name = ""
            middle_name = ""

            full_name = ""
            birth_year = 0
            new_raw = raw_input.split(";")
            for i in range(0,2):
                full_name = new_raw[0]
                birth_year = new_raw[1]
            full_name = full_name.strip()
            birth_year = birth_year.strip()
            full_name = full_name.title()

            new_str = full_name.split(" ")
            for i in range(0,3):
                first_name = new_str[0]
                last_name = new_str[2]
                middle_name = new_str[1]

            email = first_name[0].lower() + middle_name[0].lower() + last_name.lower() + "@company.com"
            id = last_name.upper() + birth_year[2:4]
            print()
            print('='*34)
            print('        THẺ THÀNH VIÊN MỚI       ')
            print('='*34)
            print(f'Họ và tên  : {full_name}')
            print(f'Mã ID      : {id}')
            print(f'Email      : {email}')
            print('='*34)
            print()
        case 4:
            print('Đã thoát chương trình')
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!" và hiển thị lại menu.')


