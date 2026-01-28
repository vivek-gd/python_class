from menu import print_course_menu
from permission import Administrator, PermissionLevel
from campus import Campus
from course import Course
from personnel import Teacher
from data_operation import log_operation
from campus_management import choose_campus_index
from teacher_management import choose_course_index,choose_teacher_index # 添加这行导入语句，引入choose_course_index函数

def manage_course(admin, campuses):
    """
    课程管理功能的主要函数，根据不同的用户选择执行相应的课程管理操作，如添加新课程、指定授课教师、查看课程学生列表等，并应用权限管理。
    """
    while True:
        print_course_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 添加新课程
                name = input('请输入课程名称：')
                price = float(input('请输入课程价格：'))
                campus_index = choose_campus_index(campuses)
                course = Course(name, price, campuses[campus_index])
                campuses[campus_index].add_course(course)
                print(f'{name} 课程已添加。')
                log_operation(f'管理员 {admin.name} 在校区 {campuses[campus_index].name} 添加课程 {name}', admin.name)
            else:
                print('您没有权限执行此操作。')
        elif choice == '2':
            # 指定授课教师
            campus_index = choose_campus_index(campuses)
            courses = campuses[campus_index].courses
            course_index = choose_course_index(courses)
            teachers = campuses[campus_index].teachers
            teacher_index = choose_teacher_index(teachers)
            campuses[campus_index].courses[course_index].set_teacher(campuses[campus_index].teachers[teacher_index])
            print(f'{campuses[campus_index].courses[course_index].name} 课程授课教师已指定。')
            log_operation(f'管理员 {admin.name} 为课程 {campuses[campus_index].courses[course_index].name} 指定授课教师 {campuses[campus_index].teachers[teacher_index].name}', admin.name)
        elif choice == '3':
            # 查看课程学生列表
            campus_index = choose_campus_index(campuses)
            courses = campuses[campus_index].courses
            course_index = choose_course_index(courses)
            course = campuses[campus_index].courses[course_index]
            print(f'{course.name} 课程学生列表：')
            for student in course.students:
                print(f'学生姓名：{student.name}')
            log_operation(f'管理员 {admin.name} 查看课程 {course.name} 的学生列表', admin.name)
        elif choice == '4':
            break
        else:
            print('无效的选择，请重新输入。')