from menu import print_employee_menu  # 导入员工管理菜单打印函数
from permission import Administrator, PermissionLevel  # 导入管理员类和权限相关类
from campus import Campus  # 导入校区类
from campus_management import choose_campus_index
from personnel import LogisticStaff, FinancialStaff, AdministrativeStaff  # 导入各类员工相关类
from data_operation import log_operation  # 假设已有这个函数用于记录操作日志，导入它


def manage_employee(admin, campuses):
    """
    员工管理功能的主要函数，根据不同的用户选择执行相应的员工管理操作，如添加员工（后勤、财务、行政）、展示员工信息等，并应用权限管理。
    """
    while True:
        print_employee_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 添加员工（后勤、财务、行政）
                campus_index = choose_campus_index(campuses)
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
                log_operation(f'管理员 {admin.name} 录入员工 {name} 信息，工号 {employee_id}，校区 {campuses[campus_index].name}，类型 {type(employee).__name__}', admin.name)
            else:
                print('您没有权限执行此操作。')
        elif choice == '2':
            # 展示员工信息
            campus_index = choose_campus_index(campuses)
            print(f'{campuses[campus_index].name} 校区员工信息：')
            for employee in campuses[campus_index].employees:
                print(f'员工姓名：{employee.name}')
                print(f'工号：{employee.employee_id}')
                print(f'类型：{type(employee).__name__}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区员工信息', admin.name)
        elif choice == '3':
            break
        else:
            print('无效的选择，请重新输入。')