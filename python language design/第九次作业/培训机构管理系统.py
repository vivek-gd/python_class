# 校区类
class Campus:
    def __init__(self, name):
        self.name = name
        self.employees = []
        self.teachers = []
        self.students = []
        self.courses = []
        self.income = 0

    def add_employee(self, employee):
        self.employees.append(employee)

    def add_teacher(self, teacher):
        self.teachers.append(teacher)

    def add_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

    def add_income(self, amount):
        self.income += amount

# 员工类
class Employee:
    def __init__(self, name, employee_id, campus):
        self.name = name
        self.employee_id = employee_id
        self.campus = campus


class LogisticStaff(Employee):
    pass


class FinancialStaff(Employee):
    pass


class AdministrativeStaff(Employee):
    pass

# 教师类
class Teacher(Employee):
    def __init__(self, name, employee_id, campus):
        super().__init__(name, employee_id, campus)
        self.teaching_courses = []

    def add_teaching_course(self, course):
        self.teaching_courses.append(course)

# 学生类
class Student:
    def __init__(self, name, phone, student_id, class_info, campus, tuition_paid):
        self.name = name
        self.phone = phone
        self.student_id = student_id
        self.class_info = class_info
        self.campus = campus
        self.tuition_paid = tuition_paid
        self.enrolled_courses = []

    def enroll_course(self, course):
        self.enrolled_courses.append(course)

    def drop_out(self):
        self.campus.students.remove(self)

#课程类
class Course:
    def __init__(self, name, price, campus):
        self.name = name
        self.price = price
        self.campus = campus
        self.teacher = None
        self.students = []

    def set_teacher(self, teacher):
        self.teacher = teacher

    def add_student(self, student):
        self.students.append(student)
        self.campus.add_income(self.price)

# 保存校区数据到文件
import pickle


def save_campuses(campuses, file_path):
    with open(file_path, 'wb') as file:
        pickle.dump(campuses, file)

# 从文件读取校区数据
def load_campuses(file_path):
    try:
        with open(file_path, 'rb') as file:
            return pickle.load(file)
    except FileNotFoundError:
        return []

# 核心代码实现
# 主程序入口
def main():
    campuses = load_campuses('campuses.dat')
    while True:
        print_main_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            manage_campus(campuses)
        elif choice == '2':
            manage_student(campuses)
        elif choice == '3':
            manage_teacher(campuses)
        elif choice == '4':
            manage_course(campuses)
        elif choice == '5':
            manage_employee(campuses)
        elif choice == '6':
            save_campuses(campuses, 'campuses.dat')
            print('感谢使用，系统已退出。')
            break
        else:
            print('无效的选择，请重新输入。')

# 各功能模块实现
# 总部与分校区管理

def manage_campus(campuses):
    while True:
        print_campus_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            # 设立总部与分校区
            name = input('请输入校区名称：')
            campuses.append(Campus(name))
            print(f'{name} 校区已设立。')
        elif choice == '2':
            # 查看校区员工数量
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区员工数量：{len(campuses[campus_index].employees)}')
        elif choice == '3':
            # 查看校区教师数量
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区教师数量：{len(campuses[campus_index].teachers)}')
        elif choice == '4':
            # 查看校区学生数量
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区学生数量：{len(campuses[campus_index].students)}')
        elif choice == '5':
            # 查看校区收入
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区收入：{campuses[campus_index].income}')
        elif choice == '6':
            break
        else:
            print('无效的选择，请重新输入。')

# 学生管理
def manage_student(campuses):
    while True:
        print_student_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            # 录入学生信息
            name = input('请输入学生姓名：')
            phone = input('请输入学生电话：')
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            student_id = input('请输入学生学号：')
            class_info = input('请输入学生班级：')
            tuition_paid = float(input('请输入学费金额：'))
            student = Student(name, phone, student_id, class_info, campuses[campus_index], tuition_paid)
            campuses[campus_index].add_student(student)
            print(f'{name} 学生信息已录入。')
        elif choice == '2':
            # 查看学生班级信息
            student_id = input('请输入学生学号：')
            for campus in campuses:
                for student in campus.students:
                    if student.student_id == student_id:
                        print(f'学生 {student.name} 所在班级：{student.class_info}')
                        print(f'所在校区：{campus.name}')
                        print(f'参与课程：{[course.name for course in student.enrolled_courses]}')
        elif choice == '3':
            # 学生退学
            student_id = input('请输入学生学号：')
            for campus in campuses:
                for student in campus.students:
                    if student.student_id == student_id:
                        student.drop_out()
                        print(f'{student.name} 已退学。')
        elif choice == '4':
            # 查看学生个人信息
            student_id = input('请输入学生学号：')
            for campus in campuses:
                for student in campus.students:
                    if student.student_id == student_id:
                        print(f'学生姓名：{student.name}')
                        print(f'电话：{student.phone}')
        elif choice == '5':
            break
        else:
            print('无效的选择，请重新输入。')

 # 教师管理
def manage_teacher(campuses):
    while True:
        print_teacher_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            # 添加教师信息
            name = input('请输入教师姓名：')
            phone = input('请输入教师电话：')
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            employee_id = input('请输入教师工号：')
            teacher = Teacher(name, phone, campuses[campus_index], employee_id)
            campuses[campus_index].add_teacher(teacher)
            print(f'{name} 教师信息已录入。')
        elif choice == '2':
            # 设置教师授课课程
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print_teacher_list(campuses[campus_index].teachers)
            teacher_index = int(input('请选择教师：')) - 1
            print_course_list(campuses[campus_index].courses)
            course_index = int(input('请选择课程：')) - 1
            campuses[campus_index].teachers[teacher_index].add_teaching_course(
                campuses[campus_index].courses[course_index])
            print(f'{campuses[campus_index].teachers[teacher_index].name} 教师授课课程已设置。')
        elif choice == '3':
            # 查看教师基本信息
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print_teacher_list(campuses[campus_index].teachers)
            teacher_index = int(input('请选择教师：')) - 1
            teacher = campuses[campus_index].teachers[teacher_index]
            print(f'教师姓名：{teacher.name}')
            print(f'电话：{teacher.phone}')
            print(f'工号：{teacher.employee_id}')
        elif choice == '4':
            # 查看教师校区与授课课程
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print_teacher_list(campuses[campus_index].teachers)
            teacher_index = int(input('请选择教师：')) - 1
            teacher = campuses[campus_index].teachers[teacher_index]
            print(f'教师 {teacher.name} 所在校区：{teacher.campus.name}')
            print(f'授课课程：{[course.name for course in teacher.teaching_courses]}')
        elif choice == '5':
            break
        else:
            print('无效的选择，请重新输入。')

# 课程管理
def manage_course(campuses):
    while True:
        print_course_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            # 添加新课程
            name = input('请输入课程名称：')
            price = float(input('请输入课程价格：'))
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            course = Course(name, price, campuses[campus_index])
            campuses[campus_index].add_course(course)
            print(f'{name} 课程已添加。')
        elif choice == '2':
            # 指定授课教师
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print_course_list(campuses[campus_index].courses)
            course_index = int(input('请选择课程：')) - 1
            print_teacher_list(campuses[campus_index].teachers)
            teacher_index = int(input('请选择教师：')) - 1
            campuses[campus_index].courses[course_index].set_teacher(campuses[campus_index].teachers[teacher_index])
            print(f'{campuses[campus_index].courses[course_index].name} 课程授课教师已指定。')
        elif choice == '3':
            # 查看课程学生列表
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print_course_list(campuses[campus_index].courses)
            course_index = int(input('请选择课程：')) - 1
            course = campuses[campus_index].courses[course_index]
            print(f'{course.name} 课程学生列表：')
            for student in course.students:
                print(f'学生姓名：{student.name}')
        elif choice == '4':
            break
        else:
            print('无效的选择，请重新输入。')

# 员工管理
def manage_employee(campuses):
    while True:
        print_employee_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            # 添加员工（后勤、财务、行政）
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            name = input('请输入员工姓名：')
            employee_id = input('请输入员工工号：')
            print('请选择员工类型：')
            print('1. 后勤')
            print('2. 财务')
            print('3. 行政')
            type_choice = input()
            if type_choice == '1':
                employee = LogisticStaff(name, employee_id, campuses[campus_index])
            elif type_choice == '2':
                employee = FinancialStaff(name, employee_id, campuses[campus_index])
            elif type_choice == '3':
                employee = AdministrativeStaff(name, employee_id, campuses[campus_index])
            else:
                print('无效的选择，请重新输入。')
                continue
            campuses[campus_index].add_employee(employee)
            print(f'{name} 员工信息已录入。')
        elif choice == '2':
            # 展示员工信息
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区员工信息：')
            for employee in campuses[campus_index].employees:
                print(f'员工姓名：{employee.name}')
                print(f'工号：{employee.employee_id}')
                print(f'类型：{type(employee).__name__}')
        elif choice == '3':
            break
        else:
            print('无效的选择，请重新输入。')

# 辅助函数
# 打印菜单函数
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

# 打印列表函数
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

# 安全与权限管理
# 用户认证
def authenticate():
    correct_username = 'admin'
    correct_password = 'admin123'
    username = input('请输入用户名：')
    password = input('请输入密码：')
    if username == correct_username and password == correct_password:
        return True
    else:
        print('用户名或密码错误，请重新登录。')
        return False

# 权限划分
# 权限枚举类
from enum import Enum

class PermissionLevel(Enum):
    READ_ONLY = 1
    LIMITED_MODIFY = 2
    FULL_CONTROL = 3

# 管理员类
class Administrator:
    def __init__(self, name, permission_level):
        self.name = name
        self.permission_level = permission_level

    def can_perform_operation(self, required_level):
        return self.permission_level.value >= required_level.value
# 数据加密
# 加密与解密函数（使用 cryptography 库实现简单的 AES 加密示例）
from cryptography.fernet import Fernet

def encrypt_data(data):
    key = Fernet.generate_key()
    cipher_suite = Fernet(key)
    encrypted_data = cipher_suite.encrypt(data.encode())
    return encrypted_data, key

def decrypt_data(encrypted_data, key):
    cipher_suite = Fernet(key)
    decrypted_data = cipher_suite.decrypt(encrypted_data).decode()
    return decrypted_data

# 在保存学生信息时应用加密（以保存学生信息为例，其他类似数据同理）
def save_student(student, file_path):
    encrypted_phone, key = encrypt_data(student.phone)
    # 这里假设将加密后的电话号码、对应的密钥以及学生其他信息（简化处理，仅示意）一起保存到文件中
    with open(file_path, 'ab') as file:
        file.write(encrypted_phone + b':' + key + b':' + student.name.encode() + b':' + student.student_id.encode() + b'\n')

# 从文件读取学生信息并解密（读取并还原学生信息）
def load_student(file_path):
    students = []
    with open(file_path, 'rb') as file:
        for line in file.readlines():
            parts = line.split(b':')
            encrypted_phone = parts[0]
            key = parts[1]
            name = parts[2].decode()
            student_id = parts[3].decode()
            phone = decrypt_data(encrypted_phone, key)
            student = Student(name, phone, student_id, "", None, 0)  # 这里简化初始化其他参数，实际需按业务补充完整
            students.append(student)
    return students

# 在各功能模块中应用权限管理（以部分功能模块为例）
# 总部与分校区管理模块应用权限管理
def manage_campus(admin, campuses):
    while True:
        print_campus_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 设立总部与分校区
                name = input('请输入校区名称：')
                campuses.append(Campus(name))
                print(f'{name} 校区已设立。')
                log_operation(f'管理员 {admin.name} 设立校区：{name}', admin.name)  # 记录操作日志，假设已有log_operation函数
            else:
                print('您没有权限执行此操作。')
        elif choice == '2':
            # 查看校区员工数量，此操作一般允许只读权限执行
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区员工数量：{len(campuses[campus_index].employees)}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区员工数量', admin.name)
        elif choice == '3':
            # 查看校区教师数量，同理允许只读权限执行
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区教师数量：{len(campuses[campus_index].teachers)}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区教师数量', admin.name)
        elif choice == '4':
            # 查看校区学生数量，允许只读权限执行
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区学生数量：{len(campuses[campus_index].students)}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区学生数量', admin.name)
        elif choice == '5':
            # 查看校区收入，允许只读权限执行
            print_campus_list(campuses)
            campus_index = int(input('请选择校区：')) - 1
            print(f'{campuses[campus_index].name} 校区收入：{campuses[campus_index].income}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区收入', admin.name)
        elif choice == '6':
            break
        else:
            print('无效的选择，请重新输入。')

# 学生管理模块应用权限管理
def manage_student(admin, campuses):
    while True:
        print_student_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 录入学生信息
                name = input('请输入学生姓名：')
                phone = input('请输入学生电话：')
                print_campus_list(campuses)
                campus_index = int(input('请选择校区：')) - 1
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


