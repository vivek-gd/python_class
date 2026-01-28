# 信息系统实验3

import re
import time


# 将字符用全角表示
def convert_to_fullwidth(text):
    result = ""
    for char in text:
        if char == " ":
            # 当遇到空格字符（在 ASCII 码中，空格的编码值是 32）时，
            # 将其转换为全角空格。全角空格在 Unicode 中的编码值是 12288。
            result += chr(12288)
        elif 32 <= ord(char) < 127:
            # 对于 ASCII 码值在 32（包含）到 127（不包含）之间的字符，
            # 这些字符通常是常见的半角英文字母、数字、标点符号等。函数将这些字符转换为对应的全角字符。
            # 使用 ord() 函数获取字符 char 的 ASCII 码值，
            # 然后进行加法运算得到全角字符的 Unicode 码值，最后再用 chr() 函数转换为字符
            result += chr(ord(char) + 65248)
        else:
            result += char
    return result


def is_valid_name(name):
    if not name: # 检查name是否为空，空字符报错
        return False
    if re.search(r'\d', name):  # \d checks for any digits (0-9)
        return False
    # chinese_pattern：
    # ^ 表示匹配字符串的开头。
    # [\u4e00-\u9fff] 是一个字符类，它表示匹配任何一个在 Unicode 编码范围内从 \u4e00 到 \u9fff 的中文字符。
    # +$ 表示匹配字符串的结尾，并且前面匹配到的中文字符要出现一次或多次。
    chinese_pattern = r'^[\u4e00-\u9fff]+$'
    # english_pattern：
    # ^ 表示匹配字符串的开头。
    # [a-zA-Z] 是一个字符类，它表示匹配任何一个英文字母（小写字母 a 到 z 或者大写字母 A 到 Z）。
    # +$ 表示匹配字符串的结尾，并且前面匹配到的英文字母要出现一次或多次。
    english_pattern = r'^[a-zA-Z\'-·]+$'
    return bool(re.match(chinese_pattern, name)) or bool(re.match(english_pattern, name))


def is_valid_qq(qq):
    try:
        # 检查qq是否是数字型字符，不是报错
        qq_num = int(qq)
        return 5 <= len(qq) <= 12
    except ValueError:
        return False



def is_valid_phone(phone):
    # r前缀：在 Python 中，字符串前面的r表示原始字符串（raw string）。
    # 使用原始字符串可以避免反斜杠（\）被当作转义字符处理。
    # 例如，在普通字符串中，\n表示换行，但在原始字符串r'\n'中，\n就是两个字符\和n。
    # r'^\d{11}$'使用原始字符串来确保正则表达式中的特殊字符（如^、\d、{、}、$）能够被正确地解释为正则表达式的语法元素，
    # 而不是被 Python 字符串的转义规则所干扰。
    pattern = r'^\d{11}$'
    return bool(re.match(pattern, phone))


def is_valid_email(email):
    # ^[a-zA-Z0-9_.+-]+：
    # ^表示匹配字符串的开头。
    # [a-zA-Z0-9_.+-]+表示匹配一个或多个字母（大小写均可）、数字、下划线_、点.、加号+或减号-。
    # @[a-zA-Z0-9-]+：
    # @是电子邮件地址中的固定符号。
    # [a-zA-Z0-9-]+表示匹配一个或多个字母（大小写均可）、数字或减号-。
    # \.[a-zA-Z0-9-.]+$：
    # \.表示匹配一个点.，这里需要转义，因为点在正则表达式中有特殊含义。
    # [a-zA-Z0-9-.]+表示匹配一个或多个字母（大小写均可）、数字、减号-或点.。
    # $表示匹配字符串的结尾。
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))


# 用于存储登录状态和用户信息
logged_in_user = None
user_info_file_path = "user_info.txt"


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

# 注册新用户函数
def register_user():
    username = input("请输入新用户名: ")
    password = input("请输入新密码: ")

    with open(user_info_file_path, 'a') as f:
        f.write(f"\n{username} {password}")

    print("注册成功，请登录。")

# 检查登录凭证
def check_login_credentials(username, password):
    with open(user_info_file_path, 'r') as f:
        lines = f.readlines()
    for line in lines:
        stored_username, stored_password = line.strip().split(' ')
        if username == stored_username and password == stored_password:
            return True
    return False


# 记录函数调用装饰器
def record_call(func):
    @staticmethod
    def wrapper(*args, **kwargs):
        # 文件以追加模式（"a"）
        with open("function_calls.txt", "a") as f:
            f.write(f"{func.__name__} was called at {time.ctime()}\n")
        return func(*args, **kwargs)

    return wrapper


# 对原功能模块函数应用装饰器
@login_required
@record_call
def add_contact(contacts):
    name = input("请输入姓名: ")
    while not is_valid_name(name):
        print("姓名应包含汉字或英文字母和特定标点符号（如'-·'），且不能包含数字，请重新输入")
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

    # 读取文件内容以获取最大的ID值
    with open("students_info.txt", "r") as f:
        lines = f.readlines()
        if lines:
            max_id = 0
            for line in lines:
                contact_info = line.strip().split(',')
                id_value = int(contact_info[0])
                if id_value > max_id:
                    max_id = id_value
        else:
            max_id = 0

    new_contact = {'ID': max_id + 1, '姓名': name, 'QQ号码': qq, '电话号码': phone, '邮箱': email}
    contacts.append(new_contact)

    try:
        # 将新添加的学生信息保存到文件
        with open("students_info.txt", "a") as f:
            line_to_write = f"{new_contact['ID']},{new_contact['姓名']},{new_contact['QQ号码']},{new_contact['电话号码']},{new_contact['邮箱']}\n"
            f.write(line_to_write)

        print("添加成功!")
        column_widths = calculate_column_widths(contacts)
        print_table_header(column_widths)
        print_table_separator(column_widths)
        print_table_row(new_contact, column_widths)
        return new_contact

    except Exception as e:
        print(f"添加联系人信息到文件时出错: {e}，添加操作失败。")

@login_required
@record_call
def delete_contact(contacts):
    while True:
        try:
            index = int(input("请输入要删除的序号，停止删除输入0: ")) - 1
            if index == -1:
                return
            '''
            if 0 <= index < len(contacts):
                del contacts[index]
                for i in range(index, len(contacts)):
                    contacts[i]['ID'] -= 1 '''

            # 更新文件中的学生信息
            with open("students_info.txt", "r") as f:
                lines = f.readlines()

            if 0 <= index < len(lines):
                deleted_contact_info = lines[index].strip().split(',')
                del lines[index]
                # 更新剩余联系人的序号
                for i in range(index, len(lines)):
                    contact_info = lines[i].strip().split(',')
                    contact_info[0] = str(int(contact_info[0]) - 1)
                    lines[i] = f"{contact_info[0]},{contact_info[1]},{contact_info[2]},{contact_info[3]},{contact_info[4]}\n"

                    # 更新文件内容
                with open("students_info.txt", "w") as f:
                    f.writelines(lines)

                print("删除成功!")
                if index == len(lines):
                    print(f"已删除最后一个数据，被删除的联系人信息为: {deleted_contact_info}")
                else:
                    show_contacts(contacts)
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

            # 读取文件内容
            with open("students_info.txt", "r") as f:
                lines = f.readlines()

                if 0 <= index < len(lines):
                    contact_info = lines[index].strip().split(',')
                    # original_contact = {
                    #     'ID': int(contact_info[0]),
                    #     '姓名': contact_info[1],
                    #     'QQ号码': contact_info[2],
                    #     '电话号码': contact_info[3],
                    #     '邮箱': contact_info[4]
                    # }

                    while True:  # 子项不符合时重新输入
                        sub_item = input("请输入要修改的子项(a:姓名/b:QQ号码/c:电话号码/d:邮箱)，不需要修改请输入空格后回车: ")
                        if sub_item == " ":
                            return
                        elif sub_item == "a":
                            new_value = input("请输入新的姓名: ")
                            while not is_valid_name(new_value):
                                print("姓名应为2个字符以上的汉字名或英文名。")
                                new_value = input("请输入新的姓名: ")
                            # original_contact['姓名'] = new_value
                            contact_info[1] = new_value
                            # print_table_header(column_widths)
                            # print_table_separator(column_widths)
                            # print_table_row(contacts[index], column_widths)
                            # break

                        elif sub_item == "b":
                            new_value = input("请输入新的QQ号码: ")
                            while not is_valid_qq(new_value):
                                print("QQ 号码应为 5-12 位数字。")
                                new_value = input("请输入新的QQ 号码: ")
                            # original_contact['QQ号码'] = new_value
                            contact_info[2] = new_value
                            # print_table_header(column_widths)
                            # print_table_separator(column_widths)
                            # print_table_row(contacts[index], column_widths)
                            # break

                        elif sub_item =="c":
                            new_value = input("请输入新的电话号码: ")
                            while not is_valid_phone(new_value):
                                print("电话号码应为 11 位数字。")
                                new_value = input("请输入新的电话号码: ")
                            # original_contact['电话号码'] = new_value
                            contact_info[3]  = new_value
                            # print_table_header(column_widths)
                            # print_table_separator(column_widths)
                            # print_table_row(contacts[index], column_widths)
                            # break

                        elif sub_item == "d":
                            new_value = input("请输入新的邮箱: ")
                            while not is_valid_email(new_value):  # 验证输入
                                print("请输入有效的邮箱地址。")
                                new_value = input("请输入新的邮箱: ")
                            # original_contact['邮箱'] = new_value
                            contact_info[4]  = new_value
                            # print_table_header(column_widths)
                            # print_table_separator(column_widths)
                            # print_table_row(contacts[index], column_widths)
                            # break
                        else:
                            print("输入的子项不正确，请重新输入。")
                            continue
                            # index = int(input("请输入要修改的序号，不需要修改请按 0 : ")) - 1
                            # 更新文件中的对应行
                            # lines[index] = f"{contact_info[0]},{contact_info[1]},{contact_info[2]},{contact_info[3]},{contact_info[4]}\n"
                            #
                            # with open("students_info.txt", "w") as f:
                            #     f.writelines(lines)
                            # 更新文件中的学生信息
                            # with open("students_info.txt", "r") as f_read:
                            #     lines = f_read.readlines()

                                # 构建修改后的行数据

                        # modified_line = lines[index] = f"{contact_info[0]},{contact_info[1]},{contact_info[2]},{contact_info[3]},{contact_info[4]}\n"
                        lines[index] = ','.join(contact_info) + '\n'

                        with open("students_info.txt", "w") as f_write:
                            f_write.writelines(lines)
                        print("修改成功！以下是修改后的联系人信息：")
                        updated_contact = {
                            'ID': contact_info[0],
                            '姓名': contact_info[1],
                            'QQ号码': contact_info[2],
                            '电话号码': contact_info[3],
                            '邮箱': contact_info[4]
                        }
                        # lines[index] = f"{contact_info[0]},{contact_info[1]},{contact_info[2]},{contact_info[3]},{contact_info[4]}\n"
                        # try:
                        #
                        #     # 更新文件中的对应行
                        #     with open("students_info.txt", "w") as f_write:
                        #         lines[index] = modified_line
                        #         f.writelines(lines)

                        # 展示修改后的联系人信息
                        # print("修改成功！以下是修改后的联系人信息：")
                        column_widths = calculate_column_widths([updated_contact])
                        print_table_header(column_widths)
                        print_table_separator(column_widths)
                        print_table_row(updated_contact, column_widths)

                        break # 修改成功后退出
                        # except Exception as e:
                        #     print(f"修改联系人信息时出错: {e}，修改操作失败，请检查文件权限及磁盘空间等情况。")

                else:
                    print("序号超出范围，请重新输入。")

        except ValueError:
            print("请输入整数序号。")


@login_required
@record_call
def find_contact(contacts):
    # 一次性读取文件内容
    with open("students_info.txt", "r") as f:
        all_lines = f.readlines()

    max_index = len(all_lines) - 1  # 序号范围应该是0到文件行数减1
    error_template = "请输入整数序号，有效范围是0到{}（输入0停止查找）。"

    while True:
        input_value = input("请输入要查找的序号（整数）或姓名：")
        try:
            index = int(input_value) - 1
            if index == -1:
                return

            if 0 <= index <= max_index:
                contact_info = all_lines[index].strip().split(',')
                contact_dict = {
                    'ID': int(contact_info[0]),
                    '姓名': contact_info[1],
                    'QQ号码': contact_info[2],
                    '电话号码': contact_info[3],
                    '邮箱': contact_info[4]
                }

                column_widths = calculate_column_widths([contact_dict])
                print_table_header(column_widths)
                print_table_separator(column_widths)
                print_table_row(contact_dict, column_widths)
                break
            else:
                print(error_template.format(max_index))
                index = int(input("请输入要查找的序号: ")) - 1
        except ValueError:
            # 如果转换为整数失败，说明输入的可能是姓名
            name = input_value
            found = False
            for line in all_lines:
                contact_info = line.strip().split(',')
                if contact_info[1] == name:
                    contact_dict = {
                        'ID': int(contact_info[0]),
                        '姓名': contact_info[1],
                        'QQ号码': contact_info[2],
                        '电话号码': contact_info[3],
                        '邮箱': contact_info[4]
                    }

                    column_widths = calculate_column_widths([contact_dict])
                    print_table_header(column_widths)
                    print_table_separator(column_widths)
                    print_table_row(contact_dict, column_widths)
                    found = True
                    break

            if not found:
                print(f"未找到姓名为 {name} 的联系人，请重新输入。")
'''
def find_contact(contacts):
    # 一次性读取文件内容
    with open("students_info.txt", "r") as f:
        all_lines = f.readlines()

    max_index = len(all_lines) + 1
    error_template = "请输入整数序号，有效范围是0到{}（输入0停止查找）。"

    while True:
        try:
            index = int(input("请输入要查找的序号，停止查找输入 0 : ")) - 1
            if index == -1:
                return


            if 0 <= index < max_index:
                contact_info = all_lines[index].strip().split(',')
                contact_dict = {
                    'ID': int(contact_info[0]),
                    '姓名': contact_info[1],
                    'QQ号码': contact_info[2],
                    '电话号码': contact_info[3],
                    '邮箱': contact_info[4]
                }

                column_widths = calculate_column_widths([contact_dict])
                print_table_header(column_widths)
                print_table_separator(column_widths)
                print_table_row(contact_dict, column_widths)
                break
                # if 0 <= index < len(contacts):
                #     column_widths = calculate_column_widths(contacts)
                #     print_table_header(column_widths)
                #     print_table_separator(column_widths)
                #     print_table_row(contacts[index], column_widths)
                #     break
                # else:
                #     print("序号不存在，请重新输入。")
                #     index = int(input("请输入要查找的序号: ") - 1)

            else:
                print(error_template.format(max_index))
                index = int(input("请输入要查找的序号: ")) - 1
        except ValueError:
            print("请输入整数序号。")
'''


@login_required
@record_call
def show_contacts(contacts):
    # 清空当前内存中的contacts列表，因为要重新从文件读取数据
    contacts.clear()

    with open("students_info.txt", "r") as f:
        lines = f.readlines()
    contacts = []
    column_widths = {}
    if not lines:
        print("此时没有数据可显示。")
        return
    for line in lines:
        contact_info = line.strip().split(',')
        contact_dict = {
            'ID': int(contact_info[0]),
            '姓名': contact_info[1],
            'QQ号码': contact_info[2],
            '电话号码': contact_info[3],
            '邮箱': contact_info[4]
        }
        contacts.append(contact_dict)

        # 计算每列的宽度
        for i, col_name in enumerate(['ID', '姓名', 'QQ号码', '电话号码', '邮箱']):
            value = contact_info[i]
            if col_name not in column_widths:
                column_widths[col_name] = len(col_name)
            column_widths[col_name] = max(column_widths[col_name], len(value))

    print_table_header(column_widths)
    print_table_separator(column_widths)
    for item in contacts:
        print_table_row(item, column_widths)

    '''
    column_widths = calculate_column_widths(contacts)
    print_table_header(column_widths)
    print_table_separator(column_widths)
    for item in contacts:
        print_table_row(item, column_widths)
    '''

def calculate_column_widths(contacts):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    column_widths = {col_name: len(col_name) for col_name in column_names}
    for item in contacts:
        for col_name in column_names:
            if col_name in item:
                value = str(item[col_name])
                column_widths[col_name] = max(column_widths[col_name], len(value))
    return column_widths


# def print_table_header(column_widths):
#     column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
# <{column_widths[col_name]}表示左对齐
#     formatted_header = [f"{col_name:{chr(12288)}<{column_widths[col_name]}}" for col_name in column_names]
#     print(f"| {convert_to_fullwidth(' | '.join(formatted_header))} |")

def print_table_header(column_widths):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    # min_width = 5  # 设置最小宽度

    formatted_header = [f"{col_name:{chr(12288)}<{column_widths[col_name]}}" for col_name in column_names]
    print(f"| {convert_to_fullwidth(' | '.join(formatted_header))} |")

def print_table_separator(column_widths):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    formatted_separator = [f"{'=' * (column_widths[col_name]):{chr(12288)}<{column_widths[col_name]}}" for col_name in
                           column_names]
    print(f"| {convert_to_fullwidth('=|='.join(formatted_separator))} |")


def print_table_row(item, column_widths):
    column_names = ['ID', '姓名', 'QQ号码', '电话号码', '邮箱']
    formatted_row = [f"{str(item.get(col_name, '')):{chr(12288)}<{column_widths[col_name]}}" for col_name in
                     column_names]
    print(f"| {convert_to_fullwidth(' | '.join(formatted_row))} |")


def main():
    global logged_in_user
    while True:
        op = input("请输入操作(l:登录/r:注册/q:退出): ")
        if op == 'l':
            username = input("请输入用户名: ")
            password = input("请输入密码: ")
            if check_login_credentials(username, password):
                logged_in_user = username
                break
            else:
                print("用户名或密码错误，请重新输入。")
        elif op == 'r':
            register_user()
        elif op == 'q':
            break
        else:
            print("输入操作不合法，请重新输入。")

    if logged_in_user:
        contacts = []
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