from permission import Administrator, PermissionLevel  # 导入管理员类和权限相关类
from campus_management import manage_campus  # 导入校区管理功能函数
from student_management import manage_student  # 导入学生管理功能函数
from teacher_management import manage_teacher  # 导入教师管理功能函数
from course_management import manage_course  # 导入课程管理功能函数
from employee_management import manage_employee  # 导入员工管理功能函数
from data_operation import load_campuses, save_campuses  # 导入校区数据加载和保存函数
from menu import print_main_menu  # 导入主菜单打印函数

# 用户认证函数（假设已有log_operation函数记录操作日志）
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


def main():
    # 先进行用户认证
    if not authenticate():
        return
    # 加载校区数据
    campuses = load_campuses('campuses.dat')
    # 创建管理员对象，假设初始权限为完全控制，实际可根据情况配置
    admin = Administrator('admin', PermissionLevel.FULL_CONTROL)
    while True:
        print_main_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            manage_campus(admin, campuses)
        elif choice == '2':
            manage_student(admin, campuses)
        elif choice == '3':
            manage_teacher(admin, campuses)
        elif choice == '4':
            manage_course(admin, campuses)
        elif choice == '5':
            manage_employee(admin, campuses)
        elif choice == '6':
            save_campuses(campuses, 'campuses.dat')
            print('感谢使用，系统已退出。')
            break
        else:
            print('无效的选择，请重新输入。')


if __name__ == "__main__":
    main()