# Biến total_students được khai báo bên ngoài vòng lặp chi nhánh
# Điều này làm tổng học viên không được reset khi sang chi nhánh mới
# Vì vậy dữ liệu của chi nhánh sau sẽ cộng dồn luôn dữ liệu của chi nhánh trước

# ===== CHI NHÁNH 1 =====

# total_students ban đầu = 0
# Nhập 30
# total_students = 0 + 30 = 30
# Nhập 25
# total_students = 30 + 25 = 55
# Nhập 28
# total_students = 55 + 28 = 83
# Hệ thống hiển thị:
# Chi nhánh 1: 83 học viên
# Kết quả này đúng
# Vì đây là lần cộng đầu tiên

# ===== CHI NHÁNH 2 =====
# total_students hiện tại vẫn là 83
# Chương trình KHÔNG reset về 0
# Nhập 20
# total_students = 83 + 20 = 103
# Nhập 22
# total_students = 103 + 22 = 125
# Nhập 18
# total_students = 125 + 18 = 143
# Hệ thống hiển thị:
# Chi nhánh 2: 143 học viên
# Sai vì:
# 143 = 83 của chi nhánh 1 + 60 của chi nhánh 2

# ===== CHI NHÁNH 3 =====
# total_students hiện tại đang là 143
# Nhập 35
# total_students = 143 + 35 = 178
# Nhập 32
# total_students = 178 + 32 = 210
# Nhập 30
# total_students = 210 + 30 = 240
# Hệ thống hiển thị:
# Chi nhánh 3: 240 học viên
# Sai vì:
# 240 = 143 trước đó + 97 của chi nhánh 3



branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}")

    # Reset tổng cho từng chi nhánh
    total_students = 0

    for classroom in range(1, class_count + 1):

        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )

        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")