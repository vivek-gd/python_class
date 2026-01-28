from functools import reduce
# 1. fliter,reduce  求素数及其和
# 判断一个数是否为素数的函数
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# 1. 使用 filter 方法求出 100 以内的素数
primes = list(filter(lambda x: is_prime(x), range(100)))

# 2. 使用 reduce 方法计算这些素数的和
sum_of_primes = reduce(lambda x, y: x + y, primes)
print("100 以内的素数：", primes)
print("这些素数的和：", sum_of_primes)

# 2. map   规范姓名
names = ['lisa', 'JACK', 'Adam']
def normalize_name(name):
    return name[0].upper() + name[1:].lower()
normalized_names = list(map(normalize_name, names))
print(normalized_names)

# 3. sorted  按照排名对list进行排序
lst = [(1, 'byd'), (3, 'xiaopeng'), (2, 'tesla'), (4, 'weilai')]

sorted_lst = sorted(lst, key=lambda x: x[0])

print(sorted_lst)

# 4. 使用闭包实现步数记录
def count_steps(original_step=0):
    current_step = original_step
    def wrapper(new_steps):
        nonlocal current_step
        current_step += new_steps
        return current_step
    return wrapper

count_steps = count_steps(10)
print(count_steps(5))
print(count_steps(5))
print(count_steps(8))