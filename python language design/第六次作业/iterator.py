import tracemalloc
import time


def process(line):
    # 这里不做实际处理，直接返回
    return


filepath = './log.txt'

# 开始跟踪内存分配
tracemalloc.start()
# 记录开始时间
start_time = time.time()

with open(filepath, 'r') as f:
    lines = f.readlines()

for line in lines:
    process(line)

# 记录结束时间
end_time = time.time()
# 获取当前内存占用和峰值内存占用
current, peak = tracemalloc.get_traced_memory()
# 停止跟踪内存分配
tracemalloc.stop()

print(f"直接读取文件到列表的方式：")
print(f"    用时：{end_time - start_time} 秒")
print(f"    内存占用：当前 {current} 字节，峰值 {peak} 字节")


class LineIterator:
    def __init__(self, filepath):
        self.file_obj = open(filepath, 'r')

    def __iter__(self):
        return self

    def __next__(self):
        line = self.file_obj.readline()
        if line:
            return line.strip()  # 去除行末的换行符等空白字符后返回
        else:
            self.file_obj.close()
            raise StopIteration


filepath = './log.txt'

# 启动内存跟踪
tracemalloc.start()
# 记录开始时间
start_time = time.time()

line_iter = LineIterator(filepath)
for line in line_iter:
    process(line)

# 记录结束时间
end_time = time.time()
# 获取当前内存占用和峰值内存占用
current, peak = tracemalloc.get_traced_memory()
# 停止跟踪内存
tracemalloc.stop()

print(f"使用自定义迭代器读取文件：")
print(f"    用时：{end_time - start_time} 秒")
print(f"    内存占用：当前 {current} 字节，峰值 {peak} 字节")

def line_generator(filepath):
    count = 0
    with open(filepath, 'r') as file:
        for line in file:
            if "Create" in line:
                yield line.strip()
                count += 1
                if count == 20:
                    break


line_gen = line_generator(filepath)
for line in line_gen:
    print(line)