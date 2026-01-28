from menu import print_teacher_menu  # 导入教师管理菜单打印函数
from permission import Administrator, PermissionLevel  # 导入管理员类和权限相关类
from campus import Campus  # 导入校区类
from personnel import Teacher  # 导入教师类
from course import Course  # 导入课程类
from data_operation import log_operation  # 假设已有这个函数用于记录操作日志，导入它
from menu import print_teacher_list, print_course_list
from campus_management import choose_campus_index

def choose_teacher_index(teachers):
    """
    辅助函数，用于让用户选择教师并返回对应的索引值，有完善的输入验证。
    """
    while True:
        print_teacher_list(teachers)
        try:
            teacher_index = int(input('请选择教师：')) - 1
            if 0 <= teacher_index < len(teachers):
                return teacher_index
            else:
                print('输入的教师编号超出范围，请重新输入。')
        except ValueError:
            print('请输入有效的数字，请重新输入。')


def choose_course_index(courses):
    """
    辅助函数，用于让用户选择课程并返回对应的索引值，有完善的输入验证。
    """
    while True:
        print_course_list(courses)
        try:
            course_index = int(input('请选择课程：')) - 1
            if 0 <= course_index < len(courses):
                return course_index
            else:
                print('输入的课程编号超出范围，请重新输入。')
        except ValueError:
            print('请输入有效的数字，请重新输入。')


def manage_teacher(admin, campuses):
    """
    教师管理功能的主要函数，根据不同的用户选择执行相应的教师管理操作，如添加教师信息、设置教师授课课程、查看教师各类信息等，并应用权限管理。
    """
    while True:
        print_teacher_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 添加教师信息
                name = input('请输入教师姓名：')
                phone = input('请输入教师电话：')
                campus_index = choose_campus_index(campuses)
                employee_id = input('请输入教师工号：')
                teacher = Teacher(name, employee_id, campuses[campus_index])
                campuses[campus_index].add_teacher(teacher)
                print(f'{name} 教师信息已录入。')
                log_operation(f'管理员 {admin.name} 录入教师 {name} 信息，工号 {employee_id}，校区 {campuses[campus_index].name}', admin.name)
            else:
                print('您没有权限执行此操作。')
        elif choice == '2':
            # 设置教师授课课程
            campus_index = choose_campus_index(campuses)
            teachers = campuses[campus_index].teachers
            teacher_index = choose_teacher_index(teachers)
            courses = campuses[campus_index].courses
            course_index = choose_course_index(courses)
            campuses[campus_index].teachers[teacher_index].add_teaching_course(
                campuses[campus_index].courses[course_index])
            print(f'{campuses[campus_index].teachers[teacher_index].name} 教师授课课程已设置。')
            log_operation(f'管理员 {admin.name} 为教师 {campuses[campus_index].teachers[teacher_index].name} 设置授课课程 {campuses[campus_index].courses[course_index].name}', admin.name)
        elif choice == '3':
            # 查看教师基本信息
            campus_index = choose_campus_index(campuses)
            teachers = campuses[campus_index].teachers
            teacher_index = choose_teacher_index(teachers)
            teacher = campuses[campus_index].teachers[teacher_index]
            print(f'教师姓名：{teacher.name}')
            print(f'电话：{teacher.phone}')
            print(f'工号：{teacher.employee_id}')
            log_operation(f'管理员 {admin.name} 查看教师 {teacher.name} 基本信息', admin.name)
        elif choice == '4':
            # 查看教师校区与授课课程
            campus_index = choose_campus_index(campuses)
            teachers = campuses[campus_index].teachers
            teacher_index = choose_teacher_index(teachers)
            teacher = campuses[campus_index].teachers[teacher_index]
            print(f'教师 {teacher.name} 所在校区：{teacher.campus.name}')
            print(f'授课课程：{[course.name for course in teacher.teaching_courses]}')
            log_operation(f'管理员 {admin.name} 查看教师 {teacher.name} 校区与授课课程信息', admin.name)
        elif choice == '5':
            break
        else:
            print('无效的选择，请重新输入。')