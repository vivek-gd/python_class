'''
4. 编写下载网页内容的函数，要求：
- 用户传入一个url，函数返回下载页面的结果（存储在html格式文件中）
- 编写装饰器，实现缓存网页内容功能
  当传入url时，如果缓存文件内有值（文件大小不为0），就优先从缓存文件中读取网页的内容。否则就去下载页面，之后缓存在文件中。
'''


import os
import requests
from functools import wraps


def cache_webpage(func):
    @wraps(func)
    def wrapper(url):
        cache_file_name = f"{url.replace('://', '_').replace('/', '_')}.html"
        if os.path.exists(cache_file_name) and os.path.getsize(cache_file_name) > 0:
            with open(cache_file_name, 'r',encoding='utf-8') as f:
                return f.read()
        else:
            result = func(url)
            with open(cache_file_name, 'w',encoding='utf-8') as f:
                f.write(result)
            return result

    return wrapper


@cache_webpage
def download_webpage(url):
    response = requests.get(url)
    return response.text
url='http://news.baidu.com'
data=download_webpage(url)
print(data)