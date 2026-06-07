grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def find_student(book, student_id):
    for index, student in enumerate(book):
        if student["id"] == student_id:
            return index

    return -1


def check_score(subject):
    while True:
        try:
            score = float(
                input(f"Nhập điểm {subject}: ").strip()
            )

            if 0 <= score <= 10:
                return score

            print("Điểm phải nằm trong khoảng từ 0 đến 10!")

        except ValueError:
            print("Điểm phải là số!")


def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(
        f"{'Mã SV':<10}"
        f"{'Tên Học Sinh':<25}"
        f"{'Điểm Toán':<15}"
        f"{'Điểm Anh':<15}"
        f"{'ĐTB':<10}"
    )

    print("-" * 75)

    for student in book:
        math_score, english_score = student["info"]

        avg = (math_score + english_score) / 2

        print(
            f"{student['id']:<10}"
            f"{student['name']:<25}"
            f"{math_score:<15}"
            f"{english_score:<15}"
            f"{avg:<10.2f}"
        )

    print("-" * 75)


def add_student(book):
    while True:
        student_id = input(
            "Nhập mã học sinh mới: "
        ).strip().upper()

        if find_student(book, student_id) == -1:
            break

        print(
            f"Lỗi: Mã học sinh {student_id} đã tồn tại! "
            "Vui lòng nhập mã khác."
        )

    while True:
        name = input(
            "Nhập tên học sinh: "
        ).strip()

        if name != "":
            break

        print("Tên không được để trống!")

    math_score = check_score("Toán")
    english_score = check_score("Anh")

    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }

    book.append(new_student)

    print(
        f"Thành công: Đã thêm học sinh "
        f"{student_id} vào hệ thống!"
    )


def update_scores(book):
    student_id = input(
        "Nhập mã học sinh cần cập nhật: "
    ).strip().upper()

    index = find_student(book, student_id)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    math_score = check_score("Toán mới")
    english_score = check_score("Anh mới")

    book[index]["info"] = (
        math_score,
        english_score
    )

    print(
        f"Thành công: Đã cập nhật điểm "
        f"cho học sinh {student_id}!"
    )


def delete_student(book):
    student_id = input(
        "Nhập mã học sinh cần xóa: "
    ).strip().upper()

    index = find_student(book, student_id)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    del book[index]

    print(
        f"Thành công: Đã xóa hồ sơ học sinh "
        f"{student_id} khỏi hệ thống!"
    )


def main():
    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
""")

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        match choice:
            case "1":
                display_grades(grade_book)

            case "2":
                add_student(grade_book)

            case "3":
                update_scores(grade_book)

            case "4":
                delete_student(grade_book)

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()