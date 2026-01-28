#在第一题的基础上，改写为给装饰器传递参数的形式来指定重复次数

def repeat_n_times(n):
    def decorator(func):
        def wrapper():
            for _ in range(n):
                func()
        return wrapper
    return decorator


@repeat_n_times(5)
def my_function():
    print("This is my function.")


my_function()