class User:
    def __init__(self, name, pwd):
        self.name = name
        self.pwd = pwd


class Account:
    def __init__(self):
        self.user_list = []  # 用户列表，数据格式：[User 对象, User 对象, User 对象]

    def login(self):
        """
        用户登录，用户输入用户名和密码并去 self.user_list 中检查用户是否合法
        """
        print('开始登录，有三次机会')
        for i in range(3):  # 3次重试机会
            username = input("请输入用户名: ")
            password = input("请输入密码: ")
            for user in self.user_list:
                if user.name == username and user.pwd == password:
                    print("登录成功！")
                    return
            print("用户名或密码错误，请重试。")
        print("3次重试机会已用完，登录失败。")

    def register(self):
        """
        用户注册，动态创建 User 对象，并添加到 self.user_list 中
        """
        print('开始注册')
        name = input("请输入用户名: ")
        pwd = input("请输入密码: ")
        new_user = User(name, pwd)
        self.user_list.append(new_user)
        print("注册成功！")

    def run(self):
        """
        主程序，先进行 2 次用户注册注册两个不同的用户，再进行用户登录（3 次重试机会）
        """
        for _ in range(2):
            self.register()
        self.login()


if __name__ == "__main__":
    obj = Account()
    obj.run()