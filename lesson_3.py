# 1. Phân tích Input/Output cho từng hàm
# Hàm chính (Main functions)
# 1. display_students(student_list)

# Input: student_list (list of dict)
# Output: Không return (None), chỉ in ra màn hình
# Mô tả: In danh sách học viên hoặc thông báo danh sách trống.

# 2. add_student(student_list)

# Input: student_list (list of dict) - truyền theo reference (sẽ thay đổi được danh sách gốc)
# Output: Không return (hoặc return True/False tùy thiết kế)
# Mô tả: Xử lý toàn bộ logic thêm học viên mới (nhập liệu, validate, chuẩn hóa, kiểm tra trùng mã, thêm vào list).

# 3. update_score(student_list)

# Input: student_list (list of dict)
# Output: Không return
# Mô tả: Tìm học viên theo mã → cập nhật điểm nếu tìm thấy.

# 4. evaluate_students(student_list)

# Input: student_list (list of dict)
# Output: Không return (chỉ in kết quả)
# Mô tả: Tính trung bình và xếp loại cho tất cả học viên.

# 5. main() (hàm điều khiển menu chính)

# Input: Không tham số
# Output: Không return
# Mô tả: Vòng lặp while hiển thị menu, nhận lựa chọn và gọi các hàm tương ứng.


# Helper Functions (Hàm phụ trợ)
# 1. validate_score(score_input)

# Input: score_input (str - giá trị người dùng nhập vào)
# Output: bool (True nếu hợp lệ, False nếu không)
# Mô tả: Kiểm tra điểm phải là số, nằm trong khoảng [0, 10].

# 2. find_student_by_id(student_list, student_id)

# Input:
# student_list (list)
# student_id (str)

# Output: int (index của học viên) hoặc None / -1 nếu không tìm thấy
# Mô tả: Tìm vị trí học viên theo mã.

# 3. get_rank(average_score)

# Input: average_score (float)
# Output: str (xếp loại: "Giỏi", "Khá", "Trung bình", "Yếu")
# Mô tả: Xác định xếp loại dựa trên thang điểm.

# Các helper nhỏ khác có thể cần:

# normalize_student_id(student_id) → str
# normalize_name(name) → str (title case)
# is_student_id_exist(student_list, student_id) → bool (tái sử dụng find_student_by_id)


# 2. Đề xuất giải pháp & Lý do thiết kế
# Nguyên tắc thiết kế chính:

# Single Responsibility Principle: Mỗi hàm chỉ làm một trách nhiệm duy nhất.
# Tái sử dụng code: Các hàm helper (validate_score, find_student_by_id, get_rank) được dùng ở nhiều nơi.
# Dễ đọc, dễ bảo trì: Thay vì một vòng while khổng lồ (spaghetti code), chương trình được chia thành nhiều hàm nhỏ, rõ ràng.
# Dễ test: Có thể test từng hàm riêng lẻ.
# Truyền tham số rõ ràng: Tránh dùng biến global.

# Lý do tách nhỏ hàm tốt hơn:

# Dễ debug: Khi có lỗi, chỉ cần kiểm tra một hàm nhỏ thay vì hàng trăm dòng.
# Tái sử dụng: validate_score dùng được cho cả thêm mới và cập nhật điểm.
# Dễ mở rộng: Muốn thêm chức năng "Xóa học viên" chỉ cần viết hàm mới, không đụng vào code cũ.
# Code sạch (Clean Code): Tên hàm rõ ràng thể hiện ý định (get_rank, find_student_by_id).
# Hợp tác nhóm tốt hơn: Nhiều lập trình viên có thể làm các hàm khác nhau song song.
# Giảm độ phức tạp: Mỗi hàm ngắn (dưới 30-40 dòng) → dễ hiểu.

# Vòng lặp while True
# Hiển thị menu
# Nhận lựa chọn (input)
# Dùng if-elif gọi hàm tương ứng
# Xử lý lựa chọn 5 → break + thông báo kết thúc

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]
# Validate dữ liệu đầu vào 

#KT trùng mã hv
def find_student_by_id(student_list, student_id):
    for index,std in enumerate(student_list):
        if std["student_id"] == student_id:
            return std
    return None

# KT Nhập điểm hợp lệ
def validate_score(score_input):
        return score_input >= 0 and score_input <= 10

#KT nhập lựa chọn 
def validate_menu():
    while True:
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
            
            if choice >= 1 and choice <= 5:
                break
            else:
                print("Chỉ nhập từ 1 - 5")
        except ValueError:
            print("Chỉ nhập từ 1 - 5")
    return choice

#KT khoảng trắng
def validate_input_emty(input):
    if str(input).strip() == "":
        return False
    return True

#KT học lực
def get_rank(average_score):
    rank = ""
    if average_score >= 8:
        rank = "Giỏi"
    elif average_score >= 6.5:
        rank = "Khá"
    elif average_score >= 5:
        rank = "Trung bình"
    else:
        rank = "Yếu"
    return rank

# Hiển thị danh sách HV
def display_students():
    if students == []:
        print("Danh sách học viên hiện đang trống.")
    else:
        print("===  Hiển thị danh sách học viên ===")
        for index,std in enumerate(students):
            print(f"{index + 1}. Mã: {std["student_id"]} | Tên: {std["name"]}   | Toán: {std["math_score"]} | Anh: {std["english_score"]}")

# Thêm học viên mới
def  add_student():
    flag = True
    new_id_std = input("Nhập id hv mới: ").upper().strip()
    if find_student_by_id(students, new_id_std):
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
    else:
        while flag:
            new_name_std = input("Nhập tên hv mới: ").title().strip()
            if not validate_input_emty(new_name_std):
                print("Vui lòng nhập tên vào")
            else:
                flag = False
                while True: 
                    try:  
                        new_math_point_std = float(input("Nhập điểm môn Toán của hv mới: "))
                        new_english_point_std = float(input("Nhập điểm môn TA của hv mới: "))

                        if validate_score(new_math_point_std) and validate_score(new_english_point_std):
                            return new_math_point_std, new_english_point_std
                    
                        print("Chỉ nhập điểm từ 0 - 10")
                    
                    except:
                        print("Chỉ nhập điểm từ 0 - 10")
        students.append({
            "student_id": new_id_std,
            "name": new_name_std,
            "math_score": new_math_point_std,
            "english_score": new_english_point_std
        })
        print("Đã thêm hv thành công")
        
def update_score():
    id_std = input("Mã học viên cần cập nhật: ").upper().strip()
    student = find_student_by_id(students, id_std)
    if not student:
        print(f"Không tìm thấy học viên mang mã [{id_std}]!")
    else:
        while True: 
            try:  
                new_math_point_std = float(input("Nhập điểm môn Toán của hv : "))
                new_english_point_std = float(input("Nhập điểm môn TA của hv : "))

                if validate_score(new_math_point_std) and validate_score(new_english_point_std):
                    break
                    
            
                print("Chỉ nhập điểm từ 0 - 10")
            
            except:
                print("Chỉ nhập điểm từ 0 - 10")
        student["math_score"] = new_math_point_std
        student["english_score"] = new_english_point_std
        print("Cập nhật điểm thành công!")
        
# Đánh giá học lực
def evaluate_students():
    print("===== Đánh giá học lực =====")
    for std in students:
        avg = (std["math_score"] + std["english_score"]) / 2
        rank = get_rank(avg)
        print(f"Mã: {std["student_id"]} | Tên: {std["name"]} | ĐTB: {avg} | Xếp loại: {rank}")
def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã học viên")
        print("4. Đánh giá học lực của toàn bộ học viên")
        print("5. Thoát chương trình")
        
        choice = validate_menu()
            
        match choice:
            case 1:
                display_students()
            case 2:
                add_student()
            case 3:
                update_score()
            case 4:
                evaluate_students()
            case 5:
                print("Thoát chương trình!")
                break
            case _:
                print("Hãy nhập từ 1 - 5")
        
if __name__ == "__main__":
    main()