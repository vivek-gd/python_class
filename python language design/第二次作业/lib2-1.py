##1. 华氏温度转换成摄氏温度
f = float(input("请输入华氏温度："))
c = (f - 32) / 1.8
print(f"摄氏温度：{c:.2f}°C")
##2. 输入年份判断是否是闰年
year = int(input("请输入年份"))
if (year % 4 ==0 and year % 100 !=0) or (year % 400 ==0):
    print(f"{year}是闰年。")
else:
    print(f"{year}不是闰年")
##3. 1~100求和
total_sum = sum(range(1,101))
print(f"1到100的和是：{total_sum}")
##4. 打印九九表
for i in range(1, 10):
    for j in range(1,i+1):
        print(f"{j}*{i}={j*i}",end="\t")
    print()
##5. 判断素数
num = int(input("请输入一个大于1的自然数"))
if num > 1:
    is_prime = True
    for i in range(2,int(num**0.5)+1):
        if num % i == 0:
            is_prime = false
            break
    if is_prime:
        print(f"{num}是素数。")
    else:
        print(f"{num}不是素数。")
else:
    print("请输入一个大于1的自然数。")

## 体脂率判断实验
gender = int(input("请输入性别(男为1，女为0)："))
while gender not in [0, 1]:
    print("性别只能输入0或者1")
    gender = int(input("请重新输入性别(男为1，女为0)："))
while True:
    try:
        age = int(input("请输入年龄："))
        break
    except ValueError:
        print("年龄输入错误，请输入整数。")
while age > 150 or age < 0:
    print("年龄范围为0-150的整数，请重新输入！")
    while True:
        try:
            age = int(input("请输入年龄："))
            break
        except ValueError:
            print("年龄输入错误，请输入整数。")
height = float(input("请输入身高（0-300厘米）："))
while height > 300 or height < 0:
    print("身高范围范围为0-300，请重新输入！")
    height = float(input("请输入身高（0-300厘米）："))
weight = float(input("请输入体重（0-300千克）："))
while weight > 300 or weight < 0:
    print("体重范围范围为0-300，请重新输入！")
    weight = float(input("请输入体重（0-300千克）："))
bmi = weight / ((height / 100) * (height / 100))
bfp = (1.2 * bmi + 0.23 * age - 5.4 - 10.8 * gender)/100
if gender == 1:
    if 0.15 <= bfp <= 0.18:
        print("先生你的体脂率为%.2f,正常，请继续保持！" % bfp)
    elif bfp < 0.15:
        print("先生你的体脂率为%.2f,偏低。" % bfp)
    else:
        print("先生你的体脂率为%.2f,偏高。" % bfp)
if gender == 0:
    if 0.25 <= bfp <= 0.28:
        print("女士你的体脂率为%.2f,正常，请继续保持！" % bfp)
    elif bfp < 0.25:
        print("女士你的体脂率为%.2f,偏低。" % bfp)
    else:
        print("女士你的体脂率为%.2f,偏高。" % bfp)
## 汉诺塔
def hanoi(n,source,target,auxiliary):
    if n>0:
        #将n-1个圆盘从源柱子移动到辅助柱子
        hanoi(n-1,source,auxiliary,target)











