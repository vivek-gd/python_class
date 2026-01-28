'''绘折线图
import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[5,6,7,8]
plt.plot(x,y,marker='o')
for a,b in zip(x,y):
    plt.text(a,b,b,ha='center',va='bottom',fontsize=12,color='r')
plt.show()
'''
import math
try:
    a=int(input('please'))
    print(math.sqrt(a))



except:
    print("bad value")
    print('using absolute value')
    print(math.sqrt(abs(a)))
