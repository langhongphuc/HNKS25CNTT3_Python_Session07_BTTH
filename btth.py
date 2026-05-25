choice = ''
raw_input = "   nGuyen vaN aN  ;  2004   "
while choice != 4:
    choice = int(input('''
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): '''))

    match choice:
        case 1:
            print(f'Chuỗi dữ liệu gốc hiện tại: \n {raw_input}')
        case 2:
            full_name = raw_input.split(';')[0].strip().title()
            birth_year = raw_input.split(';')[1].strip()
            age = 2026 - int(birth_year)
            print(f'''
[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:
- Họ và tên: {full_name}
- Tuổi hiện tại: {age}
''')
        case 3:
            full_name = raw_input.split(';')[0].strip().title()
            birth_year = raw_input.split(';')[1].strip()

            one_name = full_name.split()

            last_name = one_name[0]
            mid_name = one_name[1]
            first_name = one_name[2]

            email = (last_name[0] + mid_name[0] + first_name).lower() + '@company.com'
            id = first_name.upper() + birth_year[-2::]
            print(f'''
==============================
    THẺ THÀNH VIÊN MỚI
==============================
Họ và tên: {full_name}
Mã ID:     {email}
Email:     {id}''')        

        case 4:
            print('Chương trình đã dừng!')
            
        case _:
            print('Lựa chọn không hợp lệ')