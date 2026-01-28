class Course:
    """
    课程类，包含课程名称、价格、所属校区、授课教师以及选修该课程的学生等相关信息。
    """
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