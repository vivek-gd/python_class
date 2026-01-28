import json
import os


class Person:
    def __init__(self, name, id_number):
        self.name = name
        self.id_number = id_number

    def __str__(self):
        return f"姓名: {self.name}, 编号: {self.id_number}"

    def to_dict(self):
        return {
            "name": self.name,
            "id_number": self.id_number
        }


class Employee(Person):
    def __init__(self, name, id_number, campus):
        super().__init__(name, id_number)
        self.campus = campus

    def __str__(self):
        return f"{super().__str__()}, 校区: {self.campus}"

    def to_dict(self):
        return {
            **super().to_dict(),
            "campus": self.campus.to_dict()
        }


class LogisticEmployee(Employee):
    def __init__(self, name, id_number, campus):
        super().__init__(name, id_number, campus)
        self.employee_type = "后勤"

    def __str__(self):
        return f"后勤员工 - {super().__str__()}"

    def to_dict(self):
        result = super().to_dict()
        result["employee_type"] = self.employee_type
        return result


class FinancialEmployee(Employee):
    def __init__(self, name, id_number, campus):
        super().__init__(name, id_number, campus)
        self.employee_type = "财务"

    def __str__(self):
        return f"财务员工 - {super().__str__()}"

    def to_dict(self):
        result = super().to_dict()
        result["employee_type"] = self.employee_type
        return result

class AdministrativeEmployee(Employee):
    def __init__(self, name, id_number, campus):
        super().__init__(name, id_number, campus)
        self.employee_type = "教务"

    def __str__(self):
        return f"行政员工 - {super().__str__()}"

    def to_dict(self):
        result = super().to_dict()
        result["employee_type"] = self.employee_type
        return result


class Teacher(Person):
    def __init__(self, name, id_number, campus):
        super().__init__(name, id_number)
        self.campus = campus
        self.courses = []

    def add_course(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def __str__(self):
        course_names = ", ".join([course.name for course in self.courses])
        return f"教师 - {super().__str__()}, 校区: {self.campus}, 授课课程: {course_names}"

    def to_dict(self):
        return {
            **super().to_dict(),
            "courses": [course.name for course in self.courses]
        }


class Student(Person):
    def __init__(self, name, id_number, campus, phone):
        super().__init__(name, id_number)
        self.campus = campus
        self.phone = phone
        self.classes = []
        self.courses = []

    def enroll_class(self, class_name):
        if class_name not in self.classes:
            self.classes.append(class_name)

    def enroll_course(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def drop_out(self,tms): # 添加tms参数，用于接收TrainingManagementSystem实例
        self.classes = []
        self.courses = []
        campus = self.campus
        if self in campus.students:
            campus.students.remove(self)
        for course in self.courses:
            course.students.remove(self)
            course.campus.income -= course.price
        tms.save_data() # 调用TrainingManagementSystem实例的save_data方法保存数据

    def __str__(self):
        class_names = ", ".join(self.classes)
        course_names = ", ".join([course.name for course in self.courses])
        return f"学生 - {super().__str__()}, 校区: {self.campus}, 电话: {self.phone}, 所在班级: {class_names}, 参与课程: {course_names}"

    def to_dict(self):
        return {
            **super().to_dict(),
            "campus": self.campus.to_dict(),
            "phone": self.phone,
            "courses": [course.name for course in self.courses]
        }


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
        if isinstance(employee, Teacher):
            self.teachers.append(employee)

    def add_student(self, student):
        """添加学生到校区"""
        if student not in self.students:
            self.students.append(student)

    def add_teacher(self, teacher):
        """添加教师到校区的教师列表"""
        if teacher not in self.teachers:
            self.teachers.append(teacher)

    def remove_student(self, student):
        """从校区移除学生"""
        if student in self.students:
            self.students.remove(student)

    def get_student_count(self):
        return len(self.students)

    def add_course(self, course):
        self.courses.append(course)

    def get_employee_count(self):
        return len(self.employees)

    def get_teacher_count(self):
        return len(self.teachers)

    def __str__(self):
        return f"校区名称: {self.name}, 员工数量: {self.get_employee_count()}, 教师数量: {self.get_teacher_count()}, 学生数量: {self.get_student_count()}, 收入: {self.income} "

    def to_dict(self):
        return {
            "name": self.name,
            "income": self.income,
            "employees_count": len(self.employees),
            "teachers_count": len(self.teachers),
            "students_count": len(self.students)
        }


class Course:
    def __init__(self, name, price, campus):
        self.name = name
        self.price = price
        self.campus = campus
        self.students = []
        self.teacher = None

    def assign_teacher(self, teacher):
        self.teacher = teacher
        teacher.add_course(self)

    def enroll_student(self, student):
        if student not in self.students:
            self.students.append(student)
            self.campus.income += self.price

    def __str__(self):
        student_names = ", ".join([student.name for student in self.students])
        teacher_name = self.teacher.name if self.teacher else "无"
        return f"课程名称: {self.name}, 价格: {self.price}, 校区: {self.campus.name}, 授课教师: {teacher_name}, 学生列表: {student_names}"

    def to_dict(self):
        return {
            "name": self.name,
            "price": self.price,
            "campus": self.campus.to_dict(),
            "students": [student.name for student in self.students],
            "teacher": self.teacher.name if self.teacher else None
        }


class TrainingManagementSystem:
    def __init__(self):
        self.headquarters = Campus("总部")
        self.campuses = [self.headquarters]
        self.employees = []
        self.teachers = []
        self.students = []
        self.courses = []

    def create_campus(self, name):
        campus = Campus(name)
        self.campuses.append(campus)
        return campus

    def add_employee(self, employee):
        self.employees.append(employee)
        employee.campus.add_employee(employee)

    def add_teacher(self, teacher):
        self.teachers.append(teacher)
        teacher.campus.add_employee(teacher)
        teacher.campus.add_teacher(teacher)

    def add_student(self, student):
        self.students.append(student)
        student.campus.add_student(student)

    def add_course(self, course):
        self.courses.append(course)
        course.campus.add_course(course)

    def enroll_student_in_course(self, student_id, course_name):
        """为学生添加选课"""
        student = next((s for s in self.students if s.id_number == student_id), None)
        course = next((c for c in self.courses if c.name == course_name), None)

        if not student:
            print(f"未找到编号为 {student_id} 的学生。")
            return

        if not course:
            print(f"未找到名称为 {course_name} 的课程。")
            return

        if course in student.courses:
            print(f"学生 {student.name} 已经选修了课程 {course.name}。")
            return

        # 添加课程到学生课表
        student.enroll_course(course)
        # 添加学生到课程学生表
        course.enroll_student(student)
        print(f"学生 {student.name} 成功选修了课程 {course.name}。")

    def list_campuses(self):
        for campus in self.campuses:
            print(campus)

    def get_valid_students(self):
        valid_students = []
        for campus in self.campuses:
            valid_students.extend(campus.students)
        return valid_students

    def save_data(self):
        data_dir = "data"
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)

        def save_to_file(filename, data):
            with open(os.path.join(data_dir, filename), "w") as f:
                json.dump(data, f)

        save_to_file("campuses.json", [campus.to_dict() for campus in self.campuses])
        save_to_file("employees.json", [employee.to_dict() for employee in self.employees])
        save_to_file("teachers.json", [teacher.to_dict() for teacher in self.teachers])
        save_to_file("students.json", [student.to_dict() for student in self.students])
        save_to_file("courses.json", [course.to_dict() for course in self.courses])

    def load_data(self):
        """加载之前保存的数据并更新校区统计信息"""
        data_dir = "data"
        if not os.path.exists(data_dir):
            return

        # 加载校区数据
        campuses_data = []
        campus_file = os.path.join(data_dir, "campuses.json")
        if os.path.exists(campus_file):
            with open(campus_file, "r", encoding="utf-8") as f:
                campuses_data = json.load(f)

        self.campuses = [Campus(campus['name']) for campus in campuses_data]
        campus_map = {campus['name']: campus_obj for campus, campus_obj in zip(campuses_data, self.campuses)}

        # 加载员工、教师数据
        def load_person(filename, object_class):
            filepath = os.path.join(data_dir, filename)
            if os.path.exists(filepath):
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                result = []
                for item in data:
                    if object_class == Employee:
                        employee_type = item['employee_type']
                        if employee_type == "教务":
                            result.append(AdministrativeEmployee(
                                item['name'],
                                item['id_number'],
                                campus_map.get(item['campus']['name'])
                            ))
                        elif employee_type == "财务":
                            result.append(FinancialEmployee(
                                item['name'],
                                item['id_number'],
                                campus_map.get(item['campus']['name'])
                            ))
                        elif employee_type == "后勤":
                            result.append(LogisticEmployee(
                                item['name'],
                                item['id_number'],
                                campus_map.get(item['campus']['name'])
                            ))
                        else:
                            result.append(
                                object_class(
                                    item['name'],
                                    item['id_number'],
                                    campus_map.get(item['campus']['name'])
                                )
                            )

                # return [
                #     object_class(
                #         item['name'],
                #         item['id_number'],
                #         campus_map.get(item['campus']['name'])
                #     ) for item in data
                # ]
                return result
            return []

        self.employees = load_person("employees.json", Employee)
        self.teachers = load_person("teachers.json", Teacher)

        # 加载学生数据
        student_file = os.path.join(data_dir, "students.json")
        if os.path.exists(student_file):
            with open(student_file, "r", encoding="utf-8") as f:
                students_data = json.load(f)
            self.students = [
                Student(
                    student['name'],
                    student['id_number'],
                    campus_map.get(student['campus']['name']),
                    student['phone']
                ) for student in students_data
            ]

        # 加载课程数据
        course_file = os.path.join(data_dir, "courses.json")
        if os.path.exists(course_file):
            with open(course_file, "r", encoding="utf-8") as f:
                courses_data = json.load(f)
            self.courses = [
                Course(
                    course['name'],
                    course['price'],
                    campus_map.get(course['campus']['name'])
                ) for course in courses_data
            ]

        # 恢复关联关系
        for student in self.students:
            for course_name in student.to_dict().get('courses', []):
                course = next((c for c in self.courses if c.name == course_name), None)
                if course:
                    student.enroll_course(course)
                    course.enroll_student(student)

        for teacher in self.teachers:
            for course_name in teacher.to_dict().get('courses', []):
                course = next((c for c in self.courses if c.name == course_name), None)
                if course:
                    course.assign_teacher(teacher)

        # 更新校区人员数量统计
        for campus in self.campuses:
            campus.employees = [e for e in self.employees if e.campus == campus]
            campus.teachers = [t for t in self.teachers if t.campus == campus]
            campus.students = [s for s in self.students if s.campus == campus]

        print("数据加载完成并更新了校区人员统计信息。")

    def list_teachers(self):
        for teacher in self.teachers:
            print(teacher)

    def list_employees(self):
        for employee in self.employees:
            print(employee)


# Helper Functions for Menus
def display_menu(options, title="菜单"):
    print(f"\n--- {title} ---")
    for idx, option in enumerate(options, 1):
        print(f"{idx}. {option}")
    if title != '主菜单':
        print("0. 返回上一级")


def get_choice(options):
    while True:
        choice = input("请输入你的选择: ")
        if choice.isdigit() and 0 <= int(choice) <= len(options):
            return int(choice)
        print("无效选择，请重新输入。")


# def main():
#     system = TrainingManagementSystem()
#     system.load_data()
#
#     while True:  # 主菜单循环
#         display_menu(["总部与分校区管理", "学生管理", "教师管理", "课程管理", "员工管理", "保存数据并退出"], "主菜单")
#         choice = get_choice(["总部与分校区管理", "学生管理", "教师管理", "课程管理", "员工管理", "保存数据并退出"])
#
#         if choice == 1:
#             while True:  # 校区管理菜单
#                 display_menu(["设立分校区", "查看校区人员数量", "查看校区收入", "关闭"], "校区管理菜单")
#                 campus_choice = get_choice(["设立分校区", "查看校区人员数量", "查看校区收入", "返回主菜单"])
#                 if campus_choice == 0:
#                     break  # 返回上一级
#                 elif campus_choice == 4:
#                     return  # 返回主菜单
#                 elif campus_choice == 1:
#                     campus_name = input("请输入分校区名称: ")
#                     system.create_campus(campus_name)
#                     print(f"分校区 {campus_name} 创建成功。")
#                 elif campus_choice == 2:
#                     print("各校区人员数量：")
#                     system.list_campuses()
#                 elif campus_choice == 3:
#                     print("校区收入统计：")
#                     for campus in system.campuses:
#                         print(f"{campus.name} 收入: {campus.income}")
#
#
#         elif choice == 2:  # 学生管理
#             while True:
#                 display_menu(["添加学生", "查看学生列表", "退学处理", "学生选课", "关闭"], "学生管理菜单")
#                 student_choice = get_choice(["添加学生", "查看学生列表", "退学处理", "学生选课", "关闭"])
#                 if student_choice == 0:
#                     break
#                 elif student_choice == 1:  # 添加学生
#                     name = input("请输入学生姓名: ")
#                     id_number = input("请输入学生编号: ")
#                     campus_name = input("请输入校区名称: ")
#                     phone = input("请输入学生电话: ")
#                     campus = next((c for c in system.campuses if c.name == campus_name), None)
#                     if campus:
#                         student = Student(name, id_number, campus, phone)
#                         system.add_student(student)
#                         print(f"学生 {name} 添加成功。")
#                     else:
#                         print("校区不存在，请先创建校区。")
#                 elif student_choice == 2:  # 查看学生列表
#                     print("学生列表：")
#                     for student in system.students:
#                         print(student)
#                 elif student_choice == 3:  # 退学处理
#                     id_number = input("请输入要退学的学生编号: ")
#                     student = next((s for s in system.students if s.id_number == id_number), None)
#                     if student:
#                         student.drop_out()
#                         print(f"学生 {student.name} 已退学。")
#                     else:
#                         print("未找到该学生。")
#
#                 elif student_choice == 4:  # 学生选课
#                     student_id = input("请输入学生编号: ")
#                     course_name = input("请输入课程名称: ")
#                     system.enroll_student_in_course(student_id, course_name)
#                 elif student_choice == 5:
#                     return
#
#         elif choice == 3:
#             while True:  # 教师管理菜单
#                 display_menu(["添加教师", "查看教师列表", "关闭"], "教师管理菜单")
#                 teacher_choice = get_choice(["添加教师", "查看教师列表", "关闭"])
#                 if teacher_choice == 0:
#                     break  # 返回上一级
#                 elif teacher_choice == 3:
#                     return  # 返回主菜单
#                 elif teacher_choice == 1:
#                     name = input("请输入教师姓名: ")
#                     id_number = input("请输入教师编号: ")
#                     campus_name = input("请输入校区名称: ")
#                     campus = next((c for c in system.campuses if c.name == campus_name), None)
#                     if campus:
#                         teacher = Teacher(name, id_number, campus)
#                         system.add_teacher(teacher)
#                         print(f"教师 {name} 添加成功。")
#                     else:
#                         print("校区不存在，请先创建校区。")
#                 elif teacher_choice == 2:
#                     print("教师列表：")
#                     system.list_teachers()
#
#         elif choice == 4:
#             while True:  # 课程管理菜单
#                 display_menu(["创建课程", "分配教师到课程", "查看课程信息", "为课程添加学生", "关闭"], "课程管理菜单")
#                 course_choice = get_choice(["创建课程", "分配教师到课程", "查看课程信息", "为课程添加学生", "关闭"])
#                 if course_choice == 0:
#                     break  # 返回上一级
#                 elif course_choice == 5:
#                     return  # 返回主菜单
#                 elif course_choice == 1:  # 创建课程
#                     course_name = input("请输入课程名称: ")
#                     price = float(input("请输入课程价格: "))
#                     campus_name = input("请输入校区名称: ")
#                     campus = next((c for c in system.campuses if c.name == campus_name), None)
#                     if campus:
#                         course = Course(course_name, price, campus)
#                         system.add_course(course)
#                         print(f"课程 {course_name} 创建成功。")
#                     else:
#                         print("校区不存在，请先创建校区。")
#                 elif course_choice == 2:  # 为课程添加老师
#                     course_name = input("请输入课程名称: ")
#                     course = next((c for c in system.courses if c.name == course_name), None)
#                     if course:
#                         teacher_id = input("请输入教师编号: ")
#                         teacher = next((t for t in system.teachers if t.id_number == teacher_id), None)
#                         if teacher:
#                             course.assign_teacher(teacher)
#                             print(f"教师 {teacher.name} 已分配到课程 {course.name}。")
#                         else:
#                             print("未找到该教师。")
#                     else:
#                         print("未找到该课程。")
#                 elif course_choice == 3: # 查看课程信息
#                     print("课程信息：")
#                     for course in system.courses:
#                         print(course)
#                 elif course_choice == 4: # 为课程添加学生
#                     course_name = input("请输入课程名称: ")
#                     course = next((c for c in system.courses if c.name == course_name), None)
#                     if course:
#                         student_id = input("请输入学生编号: ")
#                         student = next((s for s in system.students if s.id_number == student_id), None)
#                         if student:
#                             course.enroll_student(student)
#                             student.enroll_course(course)
#                             print(f"学生 {student.name} 已添加到课程 {course.name}。")
#                         else:
#                             print("未找到该学生。")
#                     else:
#                         print("未找到该课程。")
#
#         elif choice == 5:
#             while True:  # 员工管理菜单
#                 display_menu(["添加员工", "查看员工列表", "关闭"], "员工管理菜单")
#                 employee_choice = get_choice(["添加员工", "查看员工列表", "关闭"])
#                 if employee_choice == 0:
#                     break  # 返回上一级
#                 elif employee_choice == 3:
#                     return  # 关闭
#                 elif employee_choice == 1: # 添加员工
#                     name = input("请输入员工姓名: ")
#                     id_number = input("请输入员工编号: ")
#                     campus_name = input("请输入校区名称: ")
#                     campus = next((c for c in system.campuses if c.name == campus_name), None)
#                     if campus:
#                         employee = Employee(name, id_number, campus)
#                         system.add_employee(employee)
#                         print(f"员工 {name} 添加成功。")
#                     else:
#                         print("校区不存在，请先创建校区。")
#                 elif employee_choice == 2: # 查看员工列表
#                     print("员工列表：")
#                     system.list_employees()
#
#         elif choice == 6:
#             system.save_data()
#             print("数据已保存，程序退出。")
#             break


def campus_management(system):
    while True:  # 校区管理菜单
        display_menu(["设立分校区", "查看校区人员数量", "查看校区收入", "关闭"], "校区管理菜单")
        campus_choice = get_choice(["设立分校区", "查看校区人员数量", "查看校区收入", "返回主菜单"])
        if campus_choice == 0:
            break  # 返回上一级
        elif campus_choice == 4:
            return  # 返回主菜单
        elif campus_choice == 1:
            campus_name = input("请输入分校区名称: ")
            system.create_campus(campus_name)
            print(f"分校区 {campus_name} 创建成功。")
        elif campus_choice == 2:
            print("各校区人员数量：")
            system.list_campuses()
        elif campus_choice == 3:
            print("校区收入统计：")
            for campus in system.campuses:
                print(f"{campus.name} 收入: {campus.income}")


def student_management(system):
    while True:
        display_menu(["添加学生", "查看学生列表", "退学处理", "学生选课", "关闭"], "学生管理菜单")
        student_choice = get_choice(["添加学生", "查看学生列表", "退学处理", "学生选课", "关闭"])
        if student_choice == 0:
            break
        elif student_choice == 1:  # 添加学生
            add_student(system)
        elif student_choice == 2:  # 查看学生列表
            print("学生列表：")
            for student in system.get_valid_students():  # 调用新方法获取有效学生列表
                print(student)
        elif student_choice == 3:  # 退学处理
            drop_out_student(system)
        elif student_choice == 4:  # 学生选课
            enroll_student_in_course(system)
        elif student_choice == 5:
            return


def add_student(system):
    name = input("请输入学生姓名: ")
    id_number = input("请输入学生编号: ")
    campus_name = input("请输入校区名称: ")
    phone = input("请输入学生电话: ")
    campus = next((c for c in system.campuses if c.name == campus_name), None)
    if campus:
        student = Student(name, id_number, campus, phone)
        system.add_student(student)
        print(f"学生 {name} 添加成功。")
    else:
        print("校区不存在，请先创建校区。")


def drop_out_student(system):
    id_number = input("请输入要退学的学生编号: ")
    student = next((s for s in system.students if s.id_number == id_number), None)
    if student:
        student.drop_out(system)  # 传递system实例给drop_out方法
        print(f"学生 {student.name} 已退学。")
    else:
        print("未找到该学生。")


def enroll_student_in_course(system):
    student_id = input("请输入学生编号: ")
    course_name = input("请输入课程名称: ")
    system.enroll_student_in_course(student_id, course_name)


def teacher_management(system):
    while True:  # 教师管理菜单
        display_menu(["添加教师", "查看教师列表", "关闭"], "教师管理菜单")
        teacher_choice = get_choice(["添加教师", "查看教师列表", "关闭"])
        if teacher_choice == 0:
            break  # 返回上一级
        elif teacher_choice == 3:
            return  # 返回主菜单
        elif teacher_choice == 1:
            add_teacher(system)
        elif teacher_choice == 2:
            print("教师列表：")
            system.list_teachers()


def add_teacher(system):
    name = input("请输入教师姓名: ")
    id_number = input("请输入教师编号: ")
    campus_name = input("请输入校区名称: ")
    campus = next((c for c in system.campuses if c.name == campus_name), None)
    if campus:
        teacher = Teacher(name, id_number, campus)
        system.add_teacher(teacher)
        print(f"教师 {name} 添加成功。")
    else:
        print("校区不存在，请先创建校区。")


def course_management(system):
    while True:  # 课程管理菜单
        display_menu(["创建课程", "分配教师到课程", "查看课程信息", "为课程添加学生", "关闭"], "课程管理菜单")
        course_choice = get_choice(["创建课程", "分配教师到课程", "查看课程信息", "为课程添加学生", "关闭"])
        if course_choice == 0:
            break  # 返回上一级
        elif course_choice == 5:
            return  # 返回主菜单
        elif course_choice == 1:  # 创建课程
            create_course(system)
        elif course_choice == 2:  # 为课程添加老师
            assign_teacher_to_course(system)
        elif course_choice == 3:  # 查看课程信息
            print("课程信息：")
            for course in system.courses:
                print(course)
        elif course_choice == 4:  # 为课程添加学生
            enroll_student_to_course(system)


def create_course(system):
    course_name = input("请输入课程名称: ")
    price = float(input("请输入课程价格: "))
    campus_name = input("请输入校区名称: ")
    campus = next((c for c in system.campuses if c.name == campus_name), None)
    if campus:
        course = Course(course_name, price, campus)
        system.add_course(course)
        print(f"课程 {course_name} 创建成功。")
    else:
        print("校区不存在，请先创建校区。")


def assign_teacher_to_course(system):
    course_name = input("请输入课程名称: ")
    course = next((c for c in system.courses if c.name == course_name), None)
    if course:
        teacher_id = input("请输入教师编号: ")
        teacher = next((t for t in system.teachers if t.id_number == teacher_id), None)
        if teacher:
            course.assign_teacher(teacher)
            print(f"教师 {teacher.name} 已分配到课程 {course.name}。")
        else:
            print("未找到该教师。")
    else:
        print("未找到该课程。")


def enroll_student_to_course(system):
    course_name = input("请输入课程名称: ")
    course = next((c for c in system.courses if c.name == course_name), None)
    if course:
        student_id = input("请输入学生编号: ")
        student = next((s for s in system.students if s.id_number == student_id), None)
        if student:
            course.enroll_student(student)
            student.enroll_course(course)
            print(f"学生 {student.name} 已添加到课程 {course.name}。")
        else:
            print("未找到该学生。")
    else:
        print("未找到该课程。")


def employee_management(system):
    while True:  # 员工管理菜单
        display_menu(["添加员工", "查看员工列表", "关闭"], "员工管理菜单")
        employee_choice = get_choice(["添加员工", "查看员工列表", "关闭"])
        if employee_choice == 0:
            break  # 返回上一级
        elif employee_choice == 3:
            return  # 关闭
        elif employee_choice == 1:  # 添加员工
            add_employee(system)
        elif employee_choice == 2:  # 查看员工列表
            print("员工列表：")
            system.list_employees()


def add_employee(system):
    name = input("请输入员工姓名: ")
    id_number = input("请输入员工编号: ")
    campus_name = input("请输入校区名称: ")
    campus = next((c for c in system.campuses if c.name == campus_name), None)
    if campus:
        # employee = Employee(name, id_number, campus)
        # system.add_employee(employee)
        # print(f"员工 {name} 添加成功。")
        print("请选择员工类型：")
        print("1. 教务")
        print("2. 财务")
        print("3. 后勤")
        type_choice = input("请输入你的选择（数字）: ")
        employee_type = ""
        if type_choice == "1":
            employee_type = "教务"
            employee = AdministrativeEmployee(name, id_number, campus)
        elif type_choice == "2":
            employee_type = "财务"
            employee = FinancialEmployee(name, id_number, campus)
        elif type_choice == "3":
            employee_type = "后勤"
            employee = LogisticEmployee(name, id_number, campus)
        else:
            print("无效的员工类型选择，请重新操作。")
            return
        system.add_employee(employee)
        print(f"{employee_type}员工 {name} 添加成功。")
    else:
        print("校区不存在，请先创建校区。")


def main():
    system = TrainingManagementSystem()
    system.load_data()
    show_main_menu(system)


def show_main_menu(system):
    while True:  # 主菜单循环
        display_menu(["总部与分校区管理", "学生管理", "教师管理", "课程管理", "员工管理", "保存数据并退出"], "主菜单")
        choice = get_choice(["总部与分校区管理", "学生管理", "教师管理", "课程管理", "员工管理", "保存数据并退出"])

        if choice == 1:
            campus_management(system)
        elif choice == 2:
            student_management(system)
        elif choice == 3:
            teacher_management(system)
        elif choice == 4:
            course_management(system)
        elif choice == 5:
            employee_management(system)
        elif choice == 6:
            system.save_data()
            print("数据已保存，程序退出。")
            break


if __name__ == '__main__':
    main()
