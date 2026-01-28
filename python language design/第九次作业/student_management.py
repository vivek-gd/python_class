from menu import print_student_menu
from permission import Administrator, PermissionLevel
from campus import Campus
from student import Student
from data_operation import log_operation
from campus_management import choose_campus_index  # 添加这行导入语句，引入choose_campus_index函数

def manage_student(admin, campuses):
    """
    学生管理功能的主要函数，根据不同的用户选择执行相应的学生管理操作，如录入学生信息、查看学生各类信息、学生退学等，并应用权限管理。
    """
    while True:
        print_student_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 录入学生信息
                name = input('请输入学生姓名：')
                phone = input('请输入学生电话：')
                campus_index = choose_campus_index(campuses)
                student_id = input('请输入学生学号：')
                class_info = input('请输入学生班级：')
                tuition_paid = float(input('请输入学费金额：'))
                student = Student(name, phone, student_id, class_info, campuses[campus_index], tuition_paid)
                campuses[campus_index].add_student(student)
                print(f'{name} 学生信息已录入。')
                log_operation(f'管理员 {admin.name} 录入学生 {name} 信息，学号 {student_id}，校区 {campuses[campus_index].name}', admin.name)
            else:
                print('您没有权限执行此操作。')
        elif choice == '2':
            # 查看学生班级信息，一般允许只读权限执行
            student_id = input('请输入学生学号：')
            for campus in campuses:
                for student in campus.students:
                    if student.student_id == student_id:
                        print(f'学生 {student.name} 所在班级：{student.class_info}')
                        print(f'所在校区：{campus.name}')
                        print(f'参与课程：{[course.name for course in student.enrolled_courses]}')
                        log_operation(f'管理员 {admin.name} 查看学生 {student.name} 班级信息，学号 {student_id}', admin.name)
        elif choice == '3':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 学生退学操作
                student_id = input('请输入学生学号：')
                for campus in campuses:
                    for student in campus.students:
                        if student.student_id == student_id:
                            student.drop_out()
                            print(f'{student.name} 已退学。')
                            log_operation(f'管理员 {admin.name} 办理学生 {student.name} 退学，学号 {student_id}', admin.name)
            else:
                print('您没有权限执行此操作。')
        elif choice == '4':
            # 查看学生个人信息，允许只读权限执行
            student_id = input('请输入学生学号：')
            for campus in campuses:
                for student in campus.students:
                    if student.student_id == student_id:
                        print(f'学生姓名：{student.name}')
                        print(f'电话：{student.phone}')
                        log_operation(f'管理员 {admin.name} 查看学生 {student.name} 个人信息，学号 {student_id}', admin.name)
        elif choice == '5':
            break
        else:
            print('无效的选择，请重新输入。')