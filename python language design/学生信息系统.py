import re
import time
import json


# 将字符用全角表示
def convert_to_fullwidth(text):
    result = ""
    for char in text:
        if char == " ":
            result += chr(12288)
        elif 32 <= ord(char) < 127:
            result += chr(ord(char) + 65248)
        else:
            result += char
    return result


def is_valid_name(name):
    pattern = r'^[\u4e00-\u9fff\.]{2,}$'
    return bool(re.match(pattern, name))


def is_valid_qq(qq):
    try:
        qq_num = int(qq)
        return len(qq) >= 5 and len(qq) <= 12
    except ValueError:
        return False


def is_valid_phone(phone):
    pattern = r'^\d{11}$'
    return bool(re.match(pattern, phone))


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))


# 用于存储登录状态和用户信息
logged_in_user = None
# 假设用户信息存储在一个名为users.json的文件中，格式如下：
# {
#     "users": [
#         {
#             "username": "admin",
#             "password": "123456"
#         },
#         {
#             "username": "user1",
#             "password": "abcdef"
#         }
#     ]
# }
users_file_path = "users.json"


# 登录验证装饰器
def login_required(func):
    @staticmethod
    def wrapper(*args, **kwargs):
        global logged_in_user
        if logged_in_user is None:
            username = input("请输入用户名: ")
            password = input("请输入密码: ")
            if check_login_credentials(username, password):
                logged_in_user = username
                return func(*args, **kwargs)
            else:
                print("用户名或密码错误，请重新输入。")
                return wrapper(*args, **kwargs)
        else:
            return func(*args, **kwargs)

    return wrapper


# 检查登录凭证
def check_login_credentials(username, password):
    with open(users_file_path, 'r') as f:
        users_data = json.load(f)
    for user in users_data["users"]:
        if user["username"] == username and user["password"] == password:
            return True
    return False


# 记录函数调用装饰器
def record_call(func):
    @staticmethod
    def wrapper(*args, **kwargs):
        with open("第六次作业/function_calls.txt", "a") as f:
            f.write(f"{func.__name__} was called at {time.ctime()}\n")
        return func(*args, **kwargs)

    return wrapper


# 对原功能模块函数应用装饰器
@login_required
@record_call
def add_contact(contacts):
    name = input("请输入姓名: ")
    while not is_valid_name(name):
        print("姓名应包含 2 个字符以上的汉字或点。")
        name = input("请输入姓名: ")

    qq = input("请输入 QQ 号码: ")
    while not is_valid_qq(qq):
        print("QQ 号码应为 5-12 位数字。")
        qq = input("请输入 QQ 号码: ")

    phone = input("请输入电话号码: ")
    while not is_valid_phone(phone):
        print("电话号码应为 11 位数字。")
        phone = input("请输入电话号码: ")

    email = input("请输入邮箱: ")
    while not is_valid_email(email):
        print("请输入有效的邮箱地址。")
        email = input("请输入邮箱: ")

    new_contact = {'ID': len(contacts) + 1, '姓名': name, 'QQ号码': qq, '电话号码': phone, '邮箱': email}
    contacts.append(new_contact)
    print("添加成功!")
    column_widths = calculate_column_widths(contacts)
    print_table_header(column_widths)
    print_table_separator(column_widths)
    print_table_row(new_contact, column_widths)
    return new_contact


@login_required
@record_call
def delete_contact(contacts):
    while True:
        try:
            index = int(input("请输入要删除的序号，停止删除输入0: ")) - 1
            if index == -1:
                return
            if 0 <= index < len(contacts):
                del contacts[index]
                for i in range(index, len(contacts)):
                    contacts[i]['ID'] -= 1
                print("删除成功!")
                break
            else:
                print("序号不存在，请重新输入。")
        except ValueError:
            print("请输入整数序号。")


@login_required
@record_call
def modify_contact(contacts):
    while True:  # 输入不符合时重新输入
        try:
            index = int(input("请输入要修改的序号，不需要修改请按 0 : ")) - 1
            if index == -1:
                return
            elif 0 <= index < len(contacts):
                column_widths = calculate_column_widths(contacts)
                print_table_header(column_widths)
                print_table_separator(column_widths)
                print_table_row(contacts[index], column_widths)

                while True:  # 子项不符合时重新输入
                    sub_item = input("请输入要修改的子项(a:姓名/b:QQ号码/c:电话号码/d:邮箱)，不需要修改请输入空格后回车: ")
                    if sub_item == " ":
                        return
                    elif sub_item == "a":
                        new_value = input("请输入新的姓名: ")
                        while not is_valid_name(new_value):
                            print("姓名应包含 2 个字符以上的汉字或点。")
                            new_value = input("请输入新的姓名: ")
                        contacts[index]['姓名'] = new_value
                        print_table_header(column_widths)
                        print_table_separator(column_widths)
                        print_table_row(contacts[index], column_widths)
                        break
                    elif sub_item == "b":
                        new_value = input("请输入新的QQ号码: ")
                        while not is_valid_qq(new_value):
                            print("QQ 号码应为 5-12 位数字。")
                            new_value = input("请输入新的QQ 号码: ")
                        contacts[index]['QQ号码'] = new_value
                        print_table_header(column_widths)
                        print_table_separator(column_widths)
                        print_table_row(contacts[index], column_widths)
                        break
                    elif sub_item == "c":
                        new_value = input("请输入新的电话号码: ")
                        while not is_valid_phone(new_value):
                            print("电话号码应为 11 位数字。")
                            new_value = input("请输入新的电话号码: ")
                        contacts[index]['电话号码'] = new_value
                        print_table_header(column_widths)
                        print_table_separator(column_widths)
                        print_table_row(contacts[index], column_widths)
                        break
                    elif sub_item == "d":
                        new_value = input("请输入新的邮箱: ")
                        while not is_valid_email(new_value):  # 验证输入
                            print("请输入有效的邮箱地址。")
                            new_value = input("请输入新的邮箱: ")
                        contacts[index]['邮箱'] = new_value
                        print_table_header(column_widths)
                        print_table_separator(column_widths)
                        print_table_row(contacts[index], column_widths)
                        break
                    else:
                        print("输入的子项不正确，请重新输入。")

                break
            else:
                print("序号不存在，请重新输入。")
        except ValueError:
            print("请输入整数序号。")


@login_required
@record_call
def find_contact(contacts):
    while True:
        try:
            index = int(input("请输入要查找的序号，停止查找输入 0 : ")) - 1
            while True:
                if index == -1:
                    return
                if 0 <= index < len(contacts):
                    column_widths = calculate_column_widths(contacts)
                    print_table_header(column_widths)
                    print_table_separator(column_widths)
                    print_table_row(contacts[index], column_widths)
                    break
                else:
                    print("序号不存在，请重新输入。")
                index = int(input("请输入要查找的序号: ")) - 1
            break
        except ValueError:
            print("请输入整数序号。")


@login_required
@record_call
def show_contacts(contacts):
    column_widths = calculate_column_widths(contacts)
    print_table_header(column_widths)
    print_table_separator(column_widths)
    for item in contacts:
        print_table_row(item, column_widths)


def calculate_column_widths(contacts):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    column_widths = {col_name: len(col_name) for col_name in column_names}
    for item in contacts:
        for col_name in column_names:
            if col_name in item:
                value = str(item[col_name])
                column_widths[col_name] = max(column_widths[col_name], len(value))
    return column_widths


def print_table_header(column_widths):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    formatted_header = [f"{col_name:{chr(12288)}<{column_widths[col_name]}}" for col_name in column_names]
    print(f"| {convert_to_fullwidth(' | '.join(formatted_header))} |")


def print_table_separator(column_widths):
    column_names = ['ID', '姓名', 'QQ号码', '公共场所卫生管理条例实施细则', '邮箱']
    formatted_separator = [f"{'=' * (column_widths[col_name]):{chr(12288)}<{column_widths[col_name]}}" for col_name in
                           column_names]
    print(f"| {convert_to_fullwidth('=|='.join(formatted_separator))} |")


def print_table_row(item, column_widths):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    formatted_row = [f"{str(item.get(col_name, '')):{chr(12288)}<{column_widths[col_name]}}" for col_name in
                     column_names]
    print(f"| {convert_to_fullwidth(' | '.join(formatted_row))} |")


def main():
    while True:
        op = input("请输入操作(a:添加/d:删除/c:修改/f:查找/s:展示/q:退出): ")
        if op == 'a':
            add_contact(contacts)
        elif op == 'd':
            delete_contact(contacts)
        elif op == 'c':
            modify_contact(contacts)
        elif op == 'f':
            find_contact(contacts)
        elif op == 's':
            show_contacts(contacts)
        elif op == 'q':
            break
        else:
            print("输入操作不合法，请重新输入。")


if __name__ == "__main__":
    ide = 0
    contacts = []
    header = "| ID | 姓名 | QQ号码 | 电话号码 | 邮箱 |"
    column_names = [col.strip() for col in header.split('|')[1:-1]]
    main()