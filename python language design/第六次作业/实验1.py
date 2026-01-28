# 实现一个装饰器，通过一次调用使函数重复执行5次
def repeat_five_times(func):
    def wrapper():
        for _ in range(5):
            func()
    return wrapper

@repeat_five_times
def my_function():
    print("This is my function.")

my_function()