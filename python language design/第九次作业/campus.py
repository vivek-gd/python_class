class Campus:
    """
    校区类，用于表示培训机构的校区，包含校区名称、校区内的员工、教师、学生、课程以及收入等相关信息。
    """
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