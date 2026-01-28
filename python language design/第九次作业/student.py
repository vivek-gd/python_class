class Student:
    """
    学生类，用于表示培训机构中的学生信息，包含学生的基本个人信息、所在校区、已缴费情况以及选修课程等相关属性和操作。
    """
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