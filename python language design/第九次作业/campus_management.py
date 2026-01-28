from menu import print_campus_menu, print_campus_list  # 添加print_campus_list的导入
from permission import PermissionLevel, Administrator
from campus import Campus
from data_operation import log_operation  # 假设已有这个函数用于记录操作日志，导入它

def choose_campus_index(campuses):
    """
    辅助函数，用于让用户选择校区并返回对应的索引值，有完善的输入验证。
    """
    while True:
        print_campus_list(campuses)
        try:
            campus_index = int(input('请选择校区：')) - 1
            if 0 <= campus_index < len(campuses):
                return campus_index
            else:
                print('输入的校区编号超出范围，请重新输入。')
        except ValueError:
            print('请输入有效的数字，请重新输入。')


def manage_campus(admin, campuses):
    """
    校区管理功能的主要函数，根据不同的用户选择执行相应的校区管理操作，如设立校区、查看校区各类人员数量、查看校区收入等，并应用权限管理。
    """
    while True:
        print_campus_menu()
        choice = input('请输入您的选择：')
        if choice == '1':
            if admin.can_perform_operation(PermissionLevel.LIMITED_MODIFY):
                # 设立总部与分校区
                name = input('请输入校区名称：')
                campuses.append(Campus(name))
                print(f'{name} 校区已设立。')
                log_operation(f'管理员 {admin.name} 设立校区：{name}', admin.name)  # 假设已有log_operation函数记录操作日志
            else:
                print('您没有权限执行此操作。')
        elif choice == '2':
            # 查看校区员工数量，此操作一般允许只读权限执行
            campus_index = choose_campus_index(campuses)
            print(f'{campuses[campus_index].name} 校区员工数量：{len(campuses[campus_index].employees)}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区员工数量', admin.name)
        elif choice == '3':
            # 查看校区教师数量，同理允许只读权限执行
            campus_index = choose_campus_index(campuses)
            print(f'{campuses[campus_index].name} 校区教师数量：{len(campuses[campus_index].teachers)}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区教师数量', admin.name)
        elif choice == '4':
            # 查看校区学生数量，允许只读权限执行
            campus_index = choose_campus_index(campuses)
            print(f'{campuses[campus_index].name} 校区学生数量：{len(campuses[campus_index].students)}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区学生数量', admin.name)
        elif choice == '5':
            # 查看校区收入，允许只读权限执行
            campus_index = choose_campus_index(campuses)
            print(f'{campuses[campus_index].name} 校区收入：{campuses[campus_index].income}')
            log_operation(f'管理员 {admin.name} 查看 {campuses[campus_index].name} 校区收入', admin.name)
        elif choice == '6':
            break
        else:
            print('无效的选择，请重新输入。')