# 11. 给定一个无序列表，列表中元素均为不重复的整数。
# 请找出列表中有没有比它前面元素都大，比它后面的元素都小的数，
# 如果不存在则返回-1，存在则显示其索引，存在多个时只显示第一个解的索引
# 如果在第一位则算作比前面的都大，在最后一位则算作比后面都小。
# 例如[1,2,3,4,5]中的1就是符合条件的第一个值。（索引为0）
def find_special_index(lst):
    for i in range(1, len(lst) - 1):  # 遍历列表中除第一个和最后一个元素外的其他元素
        if all(lst[i] > lst[j] for j in range(0, i)) and all(
                lst[i] < lst[j] for j in range(i + 1, len(lst))):  # 判断是否比前面的数大且比后面的数小
            return i

    return -1  # 如果没有找到符合条件的数，返回-1


lst = [6, 3, 4, 9, 1]
print(find_special_index(lst))
lst = [4, 3, 6, 9, 7]
print(find_special_index(lst))

# 2将list中的重复数据去重，至少使用两种方案。可以尝试结合其他数据结构。不要求保持原list顺序。
# 2.1使用集合去重
lst = [1, 2, 3, 2, 4, 1, 5]
unique_lst = list(set(lst))
print(unique_lst)
# 2.2使用字典去重
lst = [1, 2, 3, 2, 4, 1, 5]
unique_lst = list({}.fromkeys(lst).keys())  # {}.fromkeys(lst)：这里创建了一个空字典，并使用fromkeys方法将列表lst中的元素作为字典的键
print(unique_lst)
# 2.3遍历列表并判断去重
lst = [1, 2, 3, 2, 4, 1, 5]
unique_lst = []
for item in lst:
    if item not in unique_lst:
        unique_lst.append(item)
print(unique_lst)
# 2.4使用numpy库
import numpy as np

lst = [1, 2, 3, 2, 4, 1, 5]
unique_lst = np.unique(
    lst).tolist()  # np.unique(lst)会返回一个包含唯一元素的numpy数组[1, 2, 3, 4, 5]。.tolist()：许多numpy数组对象的方法之一，用于将numpy数组转换为普通的 Python 列表。
print(unique_lst)

# 33. 元组基本操作练习
# - 创建一个元组，分别进行索引、添加、长度计算、切片操作。
# 元组是不可以直接添加元素的，如果真的需要进行添加，可以使用什么样的方式实现？
# - 创建两个元组，进行连接操作。
# - 创建一个列表和元组，将其连接后打印出来。
# 3.1元组的基本操作
my_tuple = (1, 'two', 3.0, 'four', 5)

# 索引操作
print(my_tuple[0])  # 1
print(my_tuple[2])  # 3.0

# 长度计算
print(len(my_tuple))  # 5

# 切片操作
sliced_tuple = my_tuple[1:4]
print(sliced_tuple)  # ('two', 3.0, 'four')

# 将元组转换为列表，添加元素后再转换回元组。
my_tuple = (1, 'two', 3.0)
temp_list = list(my_tuple)
temp_list.append('new_element')
new_tuple = tuple(temp_list)
print(new_tuple)  # (1, 'two', 3.0, 'new_element')

# 3.2元组的连接操作
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
connected_tuple = tuple1 + tuple2
print(connected_tuple)  # (1, 2, 3, 4, 5, 6)

# 3.3列表和元组的连接并打印
my_list = [7, 8, 9]
my_tuple = (10, 11, 12)
connected = my_list + list(my_tuple)
print(connected)  # [7, 8, 9, 10, 11, 12]

# 4分别打印出以下集合的值，并说明原因。
'''
s1 = {32, 5,'c','32','11'}：打印结果：{32, 5, '11', 'c', '32'}。# 
s2 = set({32,'46',32,'aa'})：打印结果：{32, '46', 'aa'}。 # 集合自动去除了重复的元素32，并且集合中的元素没有特定的顺序。集合具有无序性，所以打印时元素的顺序可能会不同
s3 = set('4,32,46,11,32')：打印结果：{',', '1', '2', '3', '4', '6'}。# 原因：当使用set()函数传入一个字符串时，它会把字符串中的每个字符作为一个独立的元素放入集合中。这里字符串中的,也被作为一个元素。
s4 = set([1, 2, 3])：打印结果：{1, 2, 3} # 原因：将列表转换为集合，去除了列表中的重复元素（这里列表中没有重复元素），并且集合中的元素是无序的。
s5 = set((1,2,3))：打印结果：{1, 2, 3}。# 原因：将元组转换为集合，同样去除了重复元素（这里元组中没有重复元素），集合中的元素无序。
s6 = set({'a':1,'b':2,'c':3})：打印结果：{'a', 'b', 'c'}。# 原因：当使用set()函数传入一个字典时，它会把字典的键作为集合的元素，这里字典的键为'a'、'b'、'c'，所以集合中包含这三个元素，并且集合中的元素无序。
'''

# 5有如下值集合[11,22,33,44,55,66,77,88,99,100,110,200,230,330]。\
# 将所有大于66的值保存至字典的第一个key中，将等于小于66的值保存至第二个key中。 \
# 即：{‘k1’:大于66的值,‘k2’:小于等于66的值}
lst = [11, 22, 33, 44, 55, 66, 77, 88, 99, 100, 110, 200, 230, 330]
result_dict = {'k1': [], 'k2': []}
for item in lst:
    if item > 66:
        result_dict['k1'].append(item)
    else:
        result_dict['k2'].append(item)
print(result_dict)

# 6以list1中的元素作为key，以list2中的元素作为value生成一个新的字典dict2。
list1 = [1, 2, 3, 4, 5, 6, 7]
list2 = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
dict2 = {list1[i]: list2[i] for i in range(len(list1))}

# 7文本词频统计：：一篇文章，出现了哪些词？哪些词出现的最多？
import re


def word_frequency(file_path):
    word_count = {} # 定义空字典

    with open(file_path, 'r', encoding='utf-8') as f:
        # f.read()：
        # f是一个文件对象，通过open()函数打开文件后得到。
        # read()方法用于读取文件的全部内容，并以一个字符串的形式返回。
        # .lower()：字符串对象的方法。
        # 它的作用是将字符串中的所有大写字母转换为小写字母，返回一个新的字符串。
        # 在这里，它把读取到的文件内容字符串转换为小写形式，这样在后续的处理中，就可以不区分单词的大小写了。
        # 例如，“Hello” 和 “hello” 会被视为同一个单词。
        text = f.read().lower()
        # 去除特殊符号 '''r'[!"#$%&()*+,-./:;<=>?@[\]^_‘{|}~]'是要匹配的正则表达式模式。这个模式表示一个字符集合，包含了指定的所有特殊符号。
        # 方括号[]表示一个字符集合，其中的每个字符都是要匹配的对象。
        # ''是用于替换匹配到的特殊符号的字符串，即把特殊符号替换为空字符串，也就是删除这些特殊符号。
        # text是要进行替换操作的原始字符串，也就是从文件中读取到的内容。'''
        text = re.sub(r'[!"#$%&()*+,-./:;<=>?@[\]^_‘{|}~]', '', text)
        words = text.split()
        '''text.split()这行代码的作用是将字符串text按照空白字符（包括空格、制表符、换行符等）进行分割，返回一个由分割后的子字符串组成的列表。
例如，如果text = "hello world how are you"，那么text.split()将返回['hello', 'world', 'how', 'are', 'you']。'''
        for word in words:
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1
    return word_count


def top_10_words(word_count):
    sorted_words = sorted(word_count.items(), key=lambda item: item[1], reverse=True)
    for word, count in sorted_words[:10]:
        print(f'{word}: {count}')


file_path = 'hamlet.txt'
word_count = word_frequency(file_path)
top_10_words(word_count)
# 8
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        r_word_account = {}
        m_word_account = {}
        ransom_account = list(ransomNote)
        magazine_account = list(magazine)
        if len(ransom_account) > len(magazine_account):
            return False
        else:
            for item in ransom_account:
                if item in r_word_account:
                    r_word_account[item] += 1
                else:
                    r_word_account[item] = 1
            for item in magazine_account:
                if item in m_word_account:
                    m_word_account[item] += 1
                else:
                    m_word_account[item] = 1

            if all(key in m_word_account and m_word_account[key] >= value for key, value in r_word_account.items()):
                return True
            else:
                return False







