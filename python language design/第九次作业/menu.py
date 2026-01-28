def print_main_menu():
    print('欢迎使用培训机构管理系统')
    print('1. 总部与分校区管理')
    print('2. 学生管理')
    print('3. 教师管理')
    print('4. 课程管理')
    print('5. 员工管理')
    print('6. 退出系统')


def print_campus_menu():
    print('总部与分校区管理菜单：')
    print('1. 设立总部与分校区')
    print('2. 查看校区员工数量')
    print('3. 查看校区教师数量')
    print('4. 查看校区学生数量')
    print('5. 查看校区收入')
    print('6. 返回主菜单')


def print_student_menu():
    print('学生管理菜单：')
    print('1. 录入学生信息')
    print('2. 查看学生班级信息')
    print('3. 学生退学')
    print('4. 查看学生个人信息')
    print('5. 返回主菜单')


def print_teacher_menu():
    print('教师管理菜单：')
    print('1. 添加教师信息')
    print('2. 设置教师授课课程')
    print('3. 查看教师基本信息')
    print('4. 查看教师校区与授课课程')
    print('5. 返回主菜单')


def print_course_menu():
    print('课程管理菜单：')
    print('1. 添加新课程')
    print('2. 指定授课教师')
    print('3. 查看课程学生列表')
    print('4. 返回主菜单')


def print_employee_menu():
    print('员工管理菜单：')
    print('1. 添加员工（后勤、财务、行政）')
    print('2. 展示员工信息')
    print('3. 返回主菜单')


def print_campus_list(campuses):
    print('校区列表：')
    for i, campus in enumerate(campuses):
        print(f'{i + 1}. {campus.name}')


def print_teacher_list(teachers):
    print('教师列表：')
    for i, teacher in enumerate(teachers):
        print(f'{i + 1}. {teacher.name}')


def print_course_list(courses):
    print('课程列表：')
    for i, course in enumerate(courses):
        print(f'{i + 1}. {course.name}')