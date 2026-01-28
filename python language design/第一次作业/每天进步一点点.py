print("问题一____________________________")
# 每天进步 1‰
initial_level = 1
for _ in range(365):
    initial_level *= (1 + 1 / 1000)
print("每天进步 1‰，一年后的水平是：", initial_level)

# 每天退步 1‰
initial_level = 1
for _ in range(365):
    initial_level *= (1 - 1 / 1000)
print("每天退步 1‰，一年后的水平是：", initial_level)

# 每天进步 5‰
initial_level = 1
for _ in range(365):
    initial_level *= (1 + 5 / 1000)
print("每天进步 5‰，一年后的水平是：", initial_level)

# 每天退步 5‰
initial_level = 1
for _ in range(365):
    initial_level *= (1 - 5 / 1000)
print("每天退步 5‰，一年后的水平是：", initial_level)

# 每天进步 1%
initial_level = 1
for _ in range(365):
    initial_level *= (1 + 1 / 100)
print("每天进步 1%，一年后的水平是：", initial_level)

# 每天退步 1%
initial_level = 1
for _ in range(365):
    initial_level *= (1 - 1 / 100)
print("每天退步 1%，一年后的水平是：", initial_level)
print("问题二____________________________")
initial_level = 1
for day in range(1, 366):
    if day % 7 in [1, 2, 3, 4, 5]:  # 工作日
        initial_level *= 1 + 0.01
    else:  # 休息日
        initial_level *= 1 - 0.01

print("一年后的水平是：", initial_level)
print("问题三____________________________")
def calculate_level_a():
    level = 1
    for _ in range(365):
        level *= 1.01
    return level

def find_progress_for_b():
    target_level = calculate_level_a()
    low = 0
    high = 2  # 设置一个较大的初始范围
    while True:
        progress = (low + high) / 2
        level = 1
        for day in range(365):
            if day % 7 < 5:
                level *= (1 + progress)
            else:
                level *= (1 - 0.01)
        if abs(level - target_level) < 1e-9:
            return progress
        elif level < target_level:
            low = progress
        else:
            high = progress

b_progress = find_progress_for_b()
print(f"B 君工作日的进步系数应为：{b_progress:.4f}")