class Employee:
    """
    员工类，作为所有员工类型的基类，包含员工姓名、员工编号以及所属校区等基本信息。
    """
    def __init__(self, name, employee_id, campus):
        self.name = name
        self.employee_id = employee_id
        self.campus = campus


class LogisticStaff(Employee):
    """
    后勤人员类，继承自员工类。
    """
    pass


class FinancialStaff(Employee):
    """
    财务人员类，继承自员工类。
    """
    pass


class AdministrativeStaff(Employee):
    """
    行政人员类，继承自员工类。
    """
    pass


class Teacher(Employee):
    """
    教师类，继承自员工类，除基本员工信息外，还包含授课课程相关信息。
    """
    def __init__(self, name, employee_id, campus):
        super().__init__(name, employee_id, campus)
        self.teaching_courses = []

    def add_teaching_course(self, course):
        self.teaching_courses.append(course)