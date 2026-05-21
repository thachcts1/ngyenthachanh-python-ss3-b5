# Bảng
# Tên biến          | Kiểu dữ liệu | Điều kiện                  | Câu gợi ý
# employee_id       | str          | Không bỏ trống             | Bạn hãy nhập ID nhân viên
# employee_name     | str          | Không bỏ trống             | Bạn hãy nhập Tên nhân viên
# current_salary    | float        | Không bỏ trống, phải là số | Bạn hãy nhập Số lương (Number > 0)
# performance_score | float        | Không bỏ trống, phải là số | Bạn hãy nhập KPI (1.0 -> 5.0)
# experience_years  | int          | Phải là số nguyên          | Bạn hãy nhập số năm kinh nghiệm (Integer >= 0)
#
# Luồng: 
#   - Khi người dùng bắt đầu nhập cần phải hoàn thành hết tất cả thông tin mới có thể thoát,
#   sai ở thông tin nào sẽ có thông báo [LỖI] ở thông tin đó và yêu cầu người dùng nhập lại 
#   đến khi đúng mới chuyển sang thông tin tiếp theo
#   - Sau khi hoàn thành xong 1 người sẽ có câu hỏi: Tiếp tục nhập nhân viên khác? (y/n)
#       + y: Tiếp tục cho nhập nhân viên tiếp theo với yêu cầu và cách thức hoạt động như trên
#       + n: Dừng chương trình ngay lập tức

button = "y"
while button == "y":
    enter_employees_id = input("Hãy nhập ID của nhân viên: ")
    while enter_employees_id.strip() == "":
        print("[LỖI]ID nhân viên không được để TRỐNG. Vui lòng nhập lại!")
        enter_employees_id = input("Hãy nhập ID của nhân viên: ")
    
    enter_full_name = input("Hãy nhập tên nhân viên: ")
    while enter_full_name.strip() == "":
        print("[LỖI]Tên nhân viên không được để TRỐNG. Vui lòng nhập lại!")
        enter_full_name = input("Hãy nhập tên nhân viên: ")

    enter_current_salary = float(input("Hãy nhập lương nhân viên: "))
    while enter_current_salary <= 0:
        print("[LỖI]Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        enter_current_salary = float(input("Hãy nhập lương nhân viên: "))

    enter_performance = float(input("Hãy nhập điểm KPI của nhân viên: "))
    while enter_performance < 1.0 or enter_performance > 5.0:
        print("[LỖI]Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0. Vui lòng nhập lại!")
        enter_performance = float(input("Hãy nhập điểm KPI của nhân viên: "))
    
    enter_year_of_experience = int(input("Hãy nhập số năm kinh nghiệm của bạn (>= 0): "))
    while enter_year_of_experience < 0:
        print("[LỖI]Số năm kinh nghiệm phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
        enter_year_of_experience = int(input("Hãy nhập số năm kinh nghiệm của bạn (>= 0): "))

    print(f"""
    ========================================================================
                                E-PROFILE CẬP NHẬT
    ========================================================================
    - ID: {enter_employees_id}
    - Name: {enter_full_name}
    - Salary: {enter_current_salary} VNĐ
    - KPI Score: {enter_performance}/5.0
    - Experience: {enter_year_of_experience} years
    ========================================================================
                                IT SYSTEM LOG
    ========================================================================
    enter_employees_id       | {type(enter_employees_id)}
    enter_full_name          | {type(enter_full_name)}
    enter_current_salary     | {type(enter_current_salary)}
    enter_performance        | {type(enter_performance)}
    enter_year_of_experience | {type(enter_year_of_experience)}
    ________________________________________________________________________
    """)
    button = input("Do you want to enter another employee? (y/n): ")
